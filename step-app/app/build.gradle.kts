plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}

// Release signing is configured with environment variables so no secrets live in the repository:
//   TYDLIG_KEYSTORE            path to the .jks keystore file
//   TYDLIG_KEYSTORE_PASSWORD   keystore and key password
//   TYDLIG_KEY_ALIAS           alias of the signing key
val keystorePath: String? = System.getenv("TYDLIG_KEYSTORE")
val keystorePassword: String? = System.getenv("TYDLIG_KEYSTORE_PASSWORD")
val keyAliasName: String? = System.getenv("TYDLIG_KEY_ALIAS")

gradle.taskGraph.whenReady {
    val releaseRequested = allTasks.any { it.name.contains("Release") && it.project.name == "app" }
    if (releaseRequested && (keystorePath == null || keystorePassword == null || keyAliasName == null)) {
        throw GradleException(
            "Release build needs signing settings. Set TYDLIG_KEYSTORE, TYDLIG_KEYSTORE_PASSWORD " +
                "and TYDLIG_KEY_ALIAS (see README.md), or build a debug APK instead."
        )
    }
}

android {
    namespace = "io.github.ibennani.tydlig.steps"
    compileSdk = 36
    buildToolsVersion = "36.0.0"

    defaultConfig {
        applicationId = "io.github.ibennani.tydlig.steps"
        minSdk = 30
        targetSdk = 36
        versionCode = 2
        versionName = "1.0.1"
    }

    signingConfigs {
        create("release") {
            if (keystorePath != null) {
                storeFile = file(keystorePath)
                storePassword = keystorePassword
                keyAlias = keyAliasName
                keyPassword = keystorePassword
            }
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro",
            )
            if (keystorePath != null) {
                signingConfig = signingConfigs.getByName("release")
            }
        }
    }

    buildFeatures {
        compose = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.activity:activity-compose:1.9.3")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.8.7")
    implementation("androidx.datastore:datastore-preferences:1.1.1")
    implementation("androidx.health:health-services-client:1.1.0")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.9.0")
    implementation("com.google.guava:guava:33.3.1-android")

    implementation(platform("androidx.compose:compose-bom:2024.12.01"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.foundation:foundation")
    implementation("androidx.wear.compose:compose-material:1.6.2")
    implementation("androidx.wear.compose:compose-foundation:1.6.2")

    testImplementation("junit:junit:4.13.2")
}

# Health Services binds to the passive listener service by explicit component name.
-keep class se.bennani.tydlig.steps.StepsPassiveService { *; }
# The activity is referenced from the manifest; keep its name.
-keep class se.bennani.tydlig.steps.MainActivity { *; }

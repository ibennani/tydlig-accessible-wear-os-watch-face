# Google Play store listing

`google-play.json` holds the store listing texts for the watch face in every
language Google Play offers among the watch face's 38 languages (Bosnian, Irish
and Maltese have no Play store listing language). Keys are Play language codes;
each has the app name (max 30 characters), short description (max 80) and full
description (max 4000). English (en-US) is the default listing.

## Graphics

`graphics/` holds the images for the store listing: the 512 × 512 icon, the
1024 × 500 feature graphic (English and Swedish) and three 1:1 Wear OS
screenshots (night, golden hour, midday with the step goal reached). They are
made from the screenshots in `docs/images/`.

# masakhane-preprocessing 
An effective preprocessing tool for African languages (🔧 Beta version).

## Rules 
The rules help us build more intuitive preprocessors for the African language.


## Current Languages Supported
![](https://progress-bar.dev/4/?scale=1000&title=African%20languages%20added&width=120&color=babaca&suffix=)

- [Igbo](https://en.wikipedia.org/wiki/Igbo_language#Phonology)
- [Fon](https://fr.wikipedia.org/wiki/Fon_(langue)#Prononciatio)
- [Yoruba](https://en.wikipedia.org/wiki/Yoruba_language)
- Kinyarwanda (`rw`)


For Kinyarwanda, the default punctuation cleanup preserves straight and curly
apostrophes between letters as the straight ASCII apostrophe (e.g. `n’umwana`
becomes `n'umwana`). Standalone and word-edge quotation marks are removed. This
is a letter-boundary rule, not a linguistic parser, so a quote with letters on
both sides is treated as an internal apostrophe. Setting `strip_punctuation=False`
disables this rule, as well as the existing punctuation removal.

## Contributing
To offer better rules for a languages, create an issue or pull request with information like:
1. special symbols of your language.
2. Whether or not it uses diacritics.
3. Sample sentence(s) to test that the preprocessor actually takes your special symbols into consideration.

Feel free to use [this template](https://github.com/masakhane-io/masakhane-preprocessing/issues/1) to add rules for your language.
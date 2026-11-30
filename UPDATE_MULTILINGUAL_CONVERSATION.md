# Arogya Saarathi — multilingual conversation update

This update improves rule-based small-talk handling and symptom phrase coverage.

## Included changes

- Tamil and Hindi greeting, thank-you, acknowledgement, farewell, and "how are you" phrases now have separate intent handling and native-language replies.
- Thank-you phrases are checked before emergency phrase matching, so standalone thanks such as `நன்றி`, `धन्यवाद`, `ధన్యవాదాలు`, `ಧನ್ಯವಾದಗಳು`, and `Thank you` do not trigger the 112 warning.
- English courtesy phrases are accepted even when another response language is selected; the reply is still in the selected language.
- Unicode punctuation and invisible characters are normalized, including punctuation commonly appended by Indic-script speech recognition.
- Common Tamil and Hindi fever, cough, headache, and stomach-pain expressions have been expanded.
- Real emergency phrases still trigger the emergency response. A mixed message such as `நன்றி, எனக்கு மார்பு வலி` is still treated as an emergency because it contains an emergency phrase.
- Added automated tests for all five languages.

## Apply the patch to an existing project

1. Back up your current project folder.
2. Extract this ZIP.
3. Copy `healthcare_engine.py` into the root of your project, replacing the existing file.
4. The ZIP also includes `tests/test_healthcare_engine.py`; copy the `tests` folder if you want to run the tests locally.
5. From the project root, run:

```powershell
python -m unittest discover -s tests -v
```

6. Rebuild the Docker container:

```powershell
docker compose down
docker compose up --build --force-recreate -d
```

7. Open `http://localhost:3000` and hard-refresh with `Ctrl + Shift + R`.

## Important limitations

This remains a phrase-matching prototype, not open-ended language understanding, a medical diagnosis system, or clinically validated emergency triage. It recognises listed phrases and common variants; speech-to-text quality and dialect coverage depend on the browser and device. For any possible emergency, users should contact emergency services directly rather than rely on this prototype.

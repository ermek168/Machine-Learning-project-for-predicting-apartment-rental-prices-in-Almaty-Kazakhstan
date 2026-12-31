# Contributing

A useful first contribution is a reproducible example of an input that produces an unexpected prediction. Include the eight input fields, the expected behavior and the steps you followed. Leave out precise addresses, contact details and private listing links.

For code changes, run `python -m unittest -v` and `python rent_model.py` from the repository root. Include the test result and any change to validation or grouped error in your pull request. If you change the estimator, regenerate the offline demo with `python export_demo.py` and compare it with the Python prediction.

Keep the original split for comparisons. Record the collection date, permissions and selection criteria for any proposed dataset refresh. Please discuss a new data source in an issue before uploading raw records.

COMPUTER VISION/
├─ README.md
├─ .gitignore
├─ venv/                        # this virtual environment which i created for this project
├─ pyproject.toml               # (optional) or keep separate requirements.txt files
├─ LICENSE
│
├─ ml/                          # all training/inference/export lives here
│  ├─ requirements.txt
│  ├─ data/
│  │  ├─ images/                # raw class folders: crack/, dent/, corrosion/, paint_peel/, oil_leak/, normal/
│  │  ├─ train/                 # auto-created by split script
│  │  ├─ valid/
│  │  └─ test/
│  ├─ checkpoints/              # saved .pt + exported TorchScript
│  ├─ outputs/                  # logs, confusion matrices, CSVs
│  ├─ notebooks/                # experiments, EDA
│  ├─ scripts/
│  │  └─ split_dataset.py
│  └─ defectnet/
│     ├─ __init__.py
│     ├─ data.py
│     ├─ model.py
│     ├─ utils.py
│     ├─ train.py               # training loop (AMP, cosine LR, early stop)
│     ├─ infer.py               # batch predictions → CSV
│     └─ export.py              # export best.pt → model.torchscript (+ labels)
│
└─ webapp/                         # Django project (auth, home, upload, history, admin)
   ├─ requirements.txt
   ├─ manage.py
   ├─ cpweb/               # project settings/urls
   │  ├─ __init__.py
   │  ├─ asgi.py
   │  ├─ wsgi.py
   │  ├─ urls.py
   │  ├─ settings/
   │  │  ├─ __init__.py
   │  │  ├─ base.py             # common settings (apps, templates, middleware, static/media)
   │  │  ├─ dev.py              # DEBUG=True, sqlite
   │  │  └─ prod.py             # DEBUG=False, WhiteNoise, security headers
   │  └─ middleware/
   │     └─ __init__.py
   │
   ├─ apps/
   │  ├─ core/                  # home/landing, about, base layout, navbar, messages
   │  │  ├─ __init__.py
   │  │  ├─ urls.py
   │  │  ├─ views.py
   │  │  ├─ templates/
   │  │  │  ├─ base.html        # includes navbar, footer, messages block
   │  │  │  └─ core/
   │  │  │     ├─ home.html     # welcome + quick links
   │  │  │     └─ about.html
   │  │  └─ static/core/
   │  │     ├─ css/
   │  │     └─ js/
   │  │
   │  ├─ accounts/              # login/logout/register/password reset, profile
   │  │  ├─ __init__.py
   │  │  ├─ urls.py
   │  │  ├─ models.py           # (optional) extend user via OneToOne profile
   │  │  ├─ forms.py            # SignupForm, ProfileForm
   │  │  ├─ views.py            # LoginView, LogoutView, RegisterView, ProfileView
   │  │  ├─ templates/accounts/
   │  │  │  ├─ login.html
   │  │  │  ├─ register.html
   │  │  │  ├─ logout.html
   │  │  │  ├─ profile.html
   │  │  │  ├─ password_reset.html
   │  │  │  ├─ password_reset_done.html
   │  │  │  ├─ password_reset_confirm.html
   │  │  │  └─ password_reset_complete.html
   │  │  └─ emails/             # templates for password reset emails
   │  │
   │  └─ classify/              # file upload → model inference → results/history/api
   │     ├─ __init__.py
   │     ├─ urls.py
   │     ├─ models.py           # InferenceJob (user, file, pred, conf, model_version, created_at)
   │     ├─ forms.py            # UploadForm (image drag-drop)
   │     ├─ views.py            # upload, result detail, history list, delete
   │     ├─ services/
   │     │  ├─ __init__.py
   │     │  └─ model_runtime.py # loads TorchScript once; preprocess, predict, postprocess
   │     ├─ templates/classify/
   │     │  ├─ upload.html      # drag-n-drop + preview
   │     │  ├─ result.html      # prediction card with confidence
   │     │  └─ history.html     # table (paginated) of user’s past runs
   │     ├─ static/classify/
   │     │  ├─ css/
   │     │  └─ js/
   │     └─ model/              # put ML artifacts here in production
   │        ├─ model.torchscript
   │        └─ model.torchscript.labels.txt
   │
   ├─ templates/                # global overrides (optional)
   │  └─ registration/          # Django auth default templates (if using built-ins)
   ├─ static/                   # global static (brand css/js, logos)
   ├─ media/                    # uploaded user files (served in DEV only)
   ├─ scripts/                  # manage helpers (collectstatic, createsuperuser, etc.)
   ├─ Dockerfile                # (optional deploy)
   └─ Procfile                  # (optional Render/Heroku)
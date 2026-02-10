@echo off
echo Testing URLs...
curl -s -o NUL -w "Root (/): %%{http_code}\n" http://127.0.0.1:8000/
curl -s -o NUL -w "Login (/login/): %%{http_code}\n" http://127.0.0.1:8000/login/
curl -s -o NUL -w "Home (/home/): %%{http_code}\n" http://127.0.0.1:8000/home/
curl -s -o NUL -w "MyPost (/mypost/): %%{http_code}\n" http://127.0.0.1:8000/mypost/
curl -s -o NUL -w "NewPost (/newpost/): %%{http_code}\n" http://127.0.0.1:8000/newpost/
curl -s -o NUL -w "Signout (/signout/): %%{http_code}\n" http://127.0.0.1:8000/signout/
curl -s -o NUL -w "Admin (/admin/): %%{http_code}\n" http://127.0.0.1:8000/admin/
echo Done.

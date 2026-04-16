# სწრაფი ინსტრუქცია ქართულად

ეს პროექტი გაწყობილია ისე, რომ GitHub-ზე ატვირთო როგორც portfolio project.

## რას აკეთებს
- იღებს სტუმრის მოთხოვნას
- აფასებს რამდენად ღირებულია ლიდი
- აჩვენებს სასწრაფოობას
- გაძლევს შემდეგ მოქმედებას
- აბრუნებს სტრუქტურირებულ JSON პასუხს

## გაშვება

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

შემდეგ გახსენი:
`http://127.0.0.1:8000/docs`

## GitHub-ზე ატვირთვამდე
1. შექმენი ახალი repo
2. ჩააგდე ეს ფაილები
3. `.env` არ ატვირთო
4. README დატოვე ინგლისურად
5. დაამატე 2-3 screenshot Swagger-იდან
6. აღწერაში ჩაწერე:
   `AI-powered hospitality inquiry automation for hotels and guesthouses`

## Upwork-ზე როგორ გაყიდო
ეს არ გაყიდო როგორც “უბრალო ჩატბოტი”.
გაყიდე ასე:
- Hotel inquiry automation
- Guesthouse lead qualification
- Booking follow-up workflow
- AI quote assistant for hospitality


## Python 3.14 note
თუ Python 3.14 გაქვს, გამოიყენე ეს requirements 그대로. პროექტი განახლებულია Pydantic 2.12+-ზე, რადგან 2.12 შეიცავს Python 3.14-ის საწყის მხარდაჭერას.

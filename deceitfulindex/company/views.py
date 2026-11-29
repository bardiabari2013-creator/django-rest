from django.shortcuts import render
def index(req):
    return render(req,'index.html')
def blogs(req):
    return render(req,'blog.html')
def blogdetails(req):
    return render(req,'blog-details.html')
def portfoliodetails(req):
    return render(req,'portfolio-details.html')
def servicedetails(req):
    return render(req,'services-details.html')
def starter(req):
    return render(req,'starterpage.html')
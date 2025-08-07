from django.shortcuts import render 

# Create your views here.
def homepage(request):
    context={
        'name':'Yashaswini',
        'stud_id':'1001'
    }
    return render(request, 'index.html',context)
def aboutUs(request):
    return render(request,'about.html')
def service(request):
    return render(request,'service.html')
def contactus(request):
    return render(request,'contact.html')

#write logic for addition of two number
def addition(request):
    if request.method=='POST':
        var1=int(request.POST['fvalue1'])
        var2=int(request.POST['fvalue2'])

        result=var1+var2
    return render(request,'result.html',{'addresult':result})
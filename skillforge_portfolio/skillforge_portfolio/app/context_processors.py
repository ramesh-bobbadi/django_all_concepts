from  .models import CompanyInfo,Course
def context_data(request):
    data=CompanyInfo.objects.all().values()
    coursedata=Course.objects.all().values()
    return ({'data':data,'course':coursedata})
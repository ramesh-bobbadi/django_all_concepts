def contextdata(request):
   data= [
        {
            'name':'Saipavan',
            'project':'Exited to share my new python project with you all!'
        },
        {
            'name':'Chendu',
            'project':'just started learning react.js and its amazing!😍'
        },
        {
            'name':'Mani',
            'project':'i created a web application usin react native'
        },
    ]
   return {'data':data}
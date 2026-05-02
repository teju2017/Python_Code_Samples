'''
Created on 10 Feb 2026

@author: User
'''
from fastapi.applications import FastAPI

router=FastAPI()


@router.get("/getVal")
def returnSomeSampleString():
    return "Welcome to AI world"



@router.get("/getVal/One")
def getSomeValString():
    return "GetSome value String"    


@router.get("/get/persionId")
def getPersonId():
    return "GetPerson id"
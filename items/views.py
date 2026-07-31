from genericpath import exists
from urllib import response
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status, viewsets, permissions
from django.shortcuts import render
from .models import Item
from .serializers import *
from bs4 import BeautifulSoup
from datetime import date
import requests
import lxml 
import re
import logging

logger = logging.getLogger(__name__)

def get_items(name):
            
    userInput = re.sub('\s+', '+', name)
    websites = ["https://www.amazon.com/s?k=" + userInput, "https://www.newegg.com/p/pl?d=" + userInput]
    bs = []

    # Create a session for persistent connections
    session = requests.Session()
    
    # Set default headers for the session
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Cache-Control': 'max-age=0'
    })

    for website in websites:
        try:
            response = session.get(website, timeout=10)
            if response.status_code == 200:
                bs.append(BeautifulSoup(response.text, 'lxml'))
            else:
                logger.warning(f"Failed to fetch {website}, status code: {response.status_code}")
                bs.append(None)
        except requests.RequestException as e:
            logger.error(f"Error fetching {website}: {e}")
            bs.append(None)

    #todo: refactor this code
    list_all_items = []
    #amazon
    if len(bs) > 0 and bs[0] is not None:
        list_all_items.append(bs[0].findAll('div', class_="sg-col-20-of-24 s-result-item s-asin sg-col-0-of-12 sg-col-16-of-20 sg-col s-widget-spacing-small sg-col-12-of-16"))
    #newegg
    if len(bs) > 1 and bs[1] is not None:
        list_all_items.append(bs[1].find('div', class_="item-cells-wrap border-cells items-grid-view four-cells expulsion-one-cell"))

    
    
    if len(list_all_items) > 0:
        logger.info(list_all_items[0])
    if len(list_all_items) > 1:
        logger.info(list_all_items[1]) 



    for index, lists in enumerate(list_all_items):
        #amazon
        if index == 0: 
            logger.info("Entered index 0")    
            for items in lists:       
                item_name = items.find('span', class_="a-size-medium a-color-base a-text-normal")
                if item_name is not None:
                    itemname=item_name.text
                item_price = items.find('span', class_="a-offscreen")
                if item_price is not None:
                    itemprice=item_price.text
                else:
                    itemprice = "n/a"
                item_link = items.find('a', class_="a-link-normal s-underline-text s-underline-link-text s-link-style a-text-normal")['href']
                if item_link is not None:
                    itemlink = "https://amazon.com" + item_link[:item_link.index('/ref') + 4]
                else:
                    itemlink = "n/a"
                itemdate = date.today().strftime("%m-%d-%y")
                item_imagelink = items.find('img', class_="s-image")
                if item_imagelink is not None:
                    itemimagelink = item_imagelink['src']
                else:
                    itemimagelink = "n/a"
                logger.info(itemdate)
                logger.info(itemlink)
                logger.info(itemname)
                logger.info(itemprice)
                logger.info(itemimagelink)
                logger.info("============= \n") 
                if None not in (itemname, itemprice, itemlink, itemimagelink):
                    if name.lower() in itemname.lower():

                        #todo: delete/update duplicate items in database
                        if itemlink not in Item.objects.all().values_list('link', flat=True):

                            Item.objects.create(
                            date=itemdate,
                            link=itemlink,
                            price=itemprice,
                            name=itemname,
                            imagelink=itemimagelink
                        )

                else:
                    return Response("Something went wrong", status=status.HTTP_400_BAD_REQUEST)            
                
        #walmart    
        elif index == 1:
            logger.info("Entered index 1")
            for items in lists: 
                item_name = items.find('a', class_="item-title")
                if item_name is not None:
                    itemname=item_name.text
                else:
                    itemname = "n/a"
                logger.info("logger.infoing itemname")
                logger.info(itemname)
                item_price = items.find('li', class_="price-current")
                if item_price is not None:
                    itemprice=item_price.text
                else:
                    itemprice = "n/a"
                logger.info("logger.infoing itemprice")    
                logger.info(itemprice)
                item_link = items.find('a', class_="item-img")
                if item_link is not None:
                    itemlink = item_link['href']
                    
                else:
                    itemlink = "n/a"
                logger.info("logger.infoing itemlink")
                logger.info(itemlink)
                itemdate = date.today().strftime("%m-%d-%y")
                logger.info("logger.infoing itemdate")
                logger.info(itemdate)
                item_imagelink = items.find('a', class_="item-img")
                if item_imagelink is not None:
                    item_imagelink = item_imagelink.find('img')
                    itemimagelink = item_imagelink['src']

                else:
                    itemimagelink = "n/a"    
                logger.info("logger.infoing itemimagelink")
                logger.info(itemimagelink)
                
                
                
                
                logger.info("============= \n")         
                if None not in (itemname, itemprice, itemlink, itemimagelink):
                    if name.lower() in itemname.lower():

                        #todo: delete/update duplicate items in database
                        if itemlink not in Item.objects.all().values_list('link', flat=True):

                            Item.objects.create(
                            date=itemdate,
                            link=itemlink,
                            price=itemprice,
                            name=itemname,
                            imagelink=itemimagelink
                        )
 

@api_view(['GET', 'POST'])
def items_list(request):

    if request.method == 'POST':
        action = request.POST.get('type')
        logger.info("POST request recieved")
        if action == 'scrape':
            logger.info("scrape request recieved")
            name = request.POST.get('name')
            #do bs4 magic here
            get_items(name)
            logger.info("Scraping finished")
            #if name is not None:
            logger.info("Scrape success")
            return JsonResponse({"status": "Success"}, status=status.HTTP_200_OK)
                
            #else: 
            #    logger.info("Scrape failure")
            #    return JsonResponse({"status": "Failure"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
                                
        else:
            serializer = ItemSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(status=status.HTTP_201_CREATED)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
  
  
    elif request.method == 'GET':
        
        logger.info("Get request recieved")
        data = Item.objects.all()
        
        if request.GET.get('action') == 'home_search':
            search=request.GET.get('name', True)
            data = data.filter(name__icontains=search)
    
        serializer = ItemSerializer(data, context={'request': request}, many=True)
        logger.info("Retrieved serializer data")
        return Response(serializer.data)
      
    logger.info("Server error")  
    return Response(serializer.errors, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PUT', 'DELETE'])
def items_detail(request, pk):
    try:
        item = Item.objects.get(pk=pk)
    except Item.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = ItemSerializer(item, data=request.data,context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
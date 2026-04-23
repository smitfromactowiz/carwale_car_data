import requests
import json
from urllib.parse import urljoin
from varient import process
carmodelist = []
baseurl = "https://www.carwale.com/"


def extractdata(maskingName):
    cookies = {
        'CWC': 'Vjgj5iQvG4y9b4mmvSorpMYCY',
        '_cwutmz': 'utmcsr%3D%28direct%29%7Cutmgclid%3D%7Cutmccn%3D%28direct%29%7Cutmcmd%3D%28none%29%7Cutmtrm%3D%7Cutmcnt%3D',
        'CurrentLanguage': 'en',
        '_pageviews_modelid': '-1',
        '_abtest': '52',
        'languageSelected': 'en',
        '.AspNetCore.Antiforgery.9TtSrW0hzOs': 'CfDJ8JUh_GoNOjhBqUJ2d7OuCzTDMcL9mi7d2BTs6EP2gPjKMrtvosYj7eBDJ4Jki65VLSi8dKUbOCm0te0bzBa-AeLSKl2t4O7CZRWTJmxkdzwVVv5iWKCGF_Y4w_coiqgpof5Ua6YA9ZPdo-hY-AgBudQ',
        '_gcl_au': '1.1.1269029717.1776925185',
        '_ga': 'GA1.1.83629690.1776925186',
        '_carSearchType': '1',
        'BHC': 'Vjgj5iQvG4y9b4mmvSorpMYCY',
        'vernacularPopupClose': '1',
        '_fbp': 'fb.1.1776925194297.73140001386625358',
        'cebs': '1',
        '_ce.clock_data': '117%2C185.92.25.117%2C1%2Cb87543ecbc0ba610d9f06f9f2c432a46%2CChrome%2CGB',
        'FCCDCF': '%5Bnull%2Cnull%2Cnull%2C%5B%22CQjHcoAQjHcoAEsACBENCbFoAP_gAEPgABBoK3oB_C7EbCFCiDJ3IKMEMAhHABBAYsAwAAYBAwAADBIQIAQCgkEYBASAFCACCAAAKASBAAAgCAAAAUAAIAAFAABAAAwAIBAIIAAAgAAAAEAIAAAACIAAEQCAAAAEAEAAkAgAAAIASEAAAAAAAACBAAAAAAAAAAAAAAAABAEAAQAAQAAAAAAAiAAAAAAAABAIAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAABAAAAAAAQgsIgH8LsRsIUKIMFcgowQwCFcAEABiwDAABgEDAAAMEhAgBAKSQRIEAIAQIAAIAAAgBAEAACgICAAAQAAAABUAAEAADAAgEAgAQACAAABAQAAAAAAIgAARAIAAAAQAQACACAAAAgBIQAAAAAAAAIEAAAAAAAAAAAAAAAAAAQAAIADAAAAAAACIAAAAAAAAEAgQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAQAA.ILCIB_C7EbCFCiDJ3IKMEMAhXABBAYsAwAAYBAwAADBIQIAQCkkEaBASAFCACCAAAKASBAAAoCAgAAUAAIAAVAABAAAwAIBAIIEAAgAAAQEAIAAAACIAAEQCAAAAEAEAAkAgAAAIASEAAAAAAAACBAAAAAAAAAAAAAAAABAEAASAAwAAAAAAAiAAAAAAAABAIEAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAABAAAAAAAQgAAE.b8AAAAAAAAA%22%2C%222~61.89.122.161.184.196.230.314.442.445.494.550.576.827.1029.1033.1046.1047.1051.1097.1126.1166.1301.1342.1415.1725.1765.1942.1958.1987.2068.2072.2074.2107.2213.2219.2223.2224.2328.2331.2416.2501.2567.2568.2575.2657.2686.2778.2869.2878.2908.2920.2963.3005.3023.3126.3234.3235.3253.3309.3731.6931.8931.13731.15731.33931~dv.%22%2C%2259FA9CAD-0559-474C-885C-4D25FF3013C7%22%5D%2Cnull%2Cnull%2C%5B%5B32%2C%22%5B%5C%22e8318e8e-929e-4210-ac7d-a8363f441d36%5C%22%2C%5B1776925195%2C760000000%5D%5D%22%5D%5D%5D',
        '_AsktheExperts': '1',
        '__gads': 'ID=ee17b690e08328e6:T=1776929361:RT=1776929361:S=ALNI_Mbe2R_mpOFaRHg494MXAPLnXgvfng',
        '__gpi': 'UID=000013d89f05d8d7:T=1776929361:RT=1776929361:S=ALNI_MYZjLYR1u7riXB6jTWz85NWg_j7yA',
        '__eoi': 'ID=c738cdee2fd54c84:T=1776929361:RT=1776929361:S=AA-AfjbS6R5jdDnh4Gqidx-06N7T',
        '_cwutmzsrc': 'D%7CD%7CD%7CD%7CD%7CD%7CD%7CD',
        '_cwutmzmed': 'NN%7CNN%7CNN%7CNN%7CNN%7CNN%7CNN%7CNN',
        'FCNEC': '%5B%5B%22AKsRol8MDJ68grhRm8fnnOov9PZbEjLAsYkWMcYJ403H14eGgZFPJKPH6hWPiOykSLyqZhH9K7y7PwYMoAH67vwZ_pdBiikwV8mLytEwRBIGyBnnqdJcWQQbNDLVVPNXtlxxuXf5dAp_wGb5uC_70dE_6CFW_D2S0g%3D%3D%22%5D%5D',
        '_uetsid': 'e8db1f803edc11f1a7b509dd5f37f318',
        '_uetvid': 'e8db0d803edc11f1bceab959ebb51660',
        '_cwv': 'Vjgj5iQvG4y9b4mmvSorpMYCY.Vjgj5iQvG4y9b4mmvSorpMYCY.1776928504.1776929510.1776929538.2',
        'bhs_cw': 'Vjgj5iQvG4y9b4mmvSorpMYCY.fEqBQgizcq.1776928505.1776929512.1776929538.2',
        '_ce.seg.targeting': 'N4IgbgpgTgzglgewHYgFwEYA0ICGBjPAVwFtCAbHAFwgBMBlSqiNUPMuPAazQG0BdbADMEUYgH0YhAEbE4MeMl4CQABzgAPCGTERISSkuwQ8CYsWh4IOvQdT9sAcwQ5tJpJFiIkMQyDYdOWjE8Rl8cbwB3aCDJKEgAT19iHHUxCJFKAAsWECQSKWg0AAZsIigoCCQ8RNQQAFU6ABEQAF8W7GTKPEzaOggHc30ASRofO2VCJHNKAGFkGjhKLzHgdpBpuaQFpeQVtqA%3D%3D%3D',
        'cebsp_': '5',
        '_ce.s': 'lcw~1776929538972~v~f0ee9c3992c5366e59ae6e7d4007d820b26702f2~vir~returning~lva~1776929519107~vpv~0~as~false~v11ls~2bb3df30-3ee4-11f1-8507-576121caf053~v11.cs~44156~v11.s~2bb3df30-3ee4-11f1-8507-576121caf053~v11.vs~f0ee9c3992c5366e59ae6e7d4007d820b26702f2~v11.fsvd~eyJub3RNb2RpZmllZFVybCI6Imh0dHBzOi8vd3d3LmNhcndhbGUuY29tLyIsInVybCI6ImNhcndhbGUuY29tIiwicmVmIjoiIiwidXRtIjpbXX0%3D~v11.sla~1776928513194~v11.ss~1776928513207~lcw~1776929538974',
        '_ga_Z81QVQY510': 'GS2.1.s1776925185$o1$g1$t1776929541$j37$l0$h0',
    }

    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'priority': 'u=1, i',
        'referer': 'https://www.carwale.com/maruti-suzuki-cars/',
        'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'serverdomain': 'CarWale',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
        # 'cookie': 'CWC=Vjgj5iQvG4y9b4mmvSorpMYCY; _cwutmz=utmcsr%3D%28direct%29%7Cutmgclid%3D%7Cutmccn%3D%28direct%29%7Cutmcmd%3D%28none%29%7Cutmtrm%3D%7Cutmcnt%3D; CurrentLanguage=en; _pageviews_modelid=-1; _abtest=52; languageSelected=en; .AspNetCore.Antiforgery.9TtSrW0hzOs=CfDJ8JUh_GoNOjhBqUJ2d7OuCzTDMcL9mi7d2BTs6EP2gPjKMrtvosYj7eBDJ4Jki65VLSi8dKUbOCm0te0bzBa-AeLSKl2t4O7CZRWTJmxkdzwVVv5iWKCGF_Y4w_coiqgpof5Ua6YA9ZPdo-hY-AgBudQ; _gcl_au=1.1.1269029717.1776925185; _ga=GA1.1.83629690.1776925186; _carSearchType=1; BHC=Vjgj5iQvG4y9b4mmvSorpMYCY; vernacularPopupClose=1; _fbp=fb.1.1776925194297.73140001386625358; cebs=1; _ce.clock_data=117%2C185.92.25.117%2C1%2Cb87543ecbc0ba610d9f06f9f2c432a46%2CChrome%2CGB; FCCDCF=%5Bnull%2Cnull%2Cnull%2C%5B%22CQjHcoAQjHcoAEsACBENCbFoAP_gAEPgABBoK3oB_C7EbCFCiDJ3IKMEMAhHABBAYsAwAAYBAwAADBIQIAQCgkEYBASAFCACCAAAKASBAAAgCAAAAUAAIAAFAABAAAwAIBAIIAAAgAAAAEAIAAAACIAAEQCAAAAEAEAAkAgAAAIASEAAAAAAAACBAAAAAAAAAAAAAAAABAEAAQAAQAAAAAAAiAAAAAAAABAIAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAABAAAAAAAQgsIgH8LsRsIUKIMFcgowQwCFcAEABiwDAABgEDAAAMEhAgBAKSQRIEAIAQIAAIAAAgBAEAACgICAAAQAAAABUAAEAADAAgEAgAQACAAABAQAAAAAAIgAARAIAAAAQAQACACAAAAgBIQAAAAAAAAIEAAAAAAAAAAAAAAAAAAQAAIADAAAAAAACIAAAAAAAAEAgQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAQAA.ILCIB_C7EbCFCiDJ3IKMEMAhXABBAYsAwAAYBAwAADBIQIAQCkkEaBASAFCACCAAAKASBAAAoCAgAAUAAIAAVAABAAAwAIBAIIEAAgAAAQEAIAAAACIAAEQCAAAAEAEAAkAgAAAIASEAAAAAAAACBAAAAAAAAAAAAAAAABAEAASAAwAAAAAAAiAAAAAAAABAIEAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAABAAAAAAAQgAAE.b8AAAAAAAAA%22%2C%222~61.89.122.161.184.196.230.314.442.445.494.550.576.827.1029.1033.1046.1047.1051.1097.1126.1166.1301.1342.1415.1725.1765.1942.1958.1987.2068.2072.2074.2107.2213.2219.2223.2224.2328.2331.2416.2501.2567.2568.2575.2657.2686.2778.2869.2878.2908.2920.2963.3005.3023.3126.3234.3235.3253.3309.3731.6931.8931.13731.15731.33931~dv.%22%2C%2259FA9CAD-0559-474C-885C-4D25FF3013C7%22%5D%2Cnull%2Cnull%2C%5B%5B32%2C%22%5B%5C%22e8318e8e-929e-4210-ac7d-a8363f441d36%5C%22%2C%5B1776925195%2C760000000%5D%5D%22%5D%5D%5D; _AsktheExperts=1; __gads=ID=ee17b690e08328e6:T=1776929361:RT=1776929361:S=ALNI_Mbe2R_mpOFaRHg494MXAPLnXgvfng; __gpi=UID=000013d89f05d8d7:T=1776929361:RT=1776929361:S=ALNI_MYZjLYR1u7riXB6jTWz85NWg_j7yA; __eoi=ID=c738cdee2fd54c84:T=1776929361:RT=1776929361:S=AA-AfjbS6R5jdDnh4Gqidx-06N7T; _cwutmzsrc=D%7CD%7CD%7CD%7CD%7CD%7CD%7CD; _cwutmzmed=NN%7CNN%7CNN%7CNN%7CNN%7CNN%7CNN%7CNN; FCNEC=%5B%5B%22AKsRol8MDJ68grhRm8fnnOov9PZbEjLAsYkWMcYJ403H14eGgZFPJKPH6hWPiOykSLyqZhH9K7y7PwYMoAH67vwZ_pdBiikwV8mLytEwRBIGyBnnqdJcWQQbNDLVVPNXtlxxuXf5dAp_wGb5uC_70dE_6CFW_D2S0g%3D%3D%22%5D%5D; _uetsid=e8db1f803edc11f1a7b509dd5f37f318; _uetvid=e8db0d803edc11f1bceab959ebb51660; _cwv=Vjgj5iQvG4y9b4mmvSorpMYCY.Vjgj5iQvG4y9b4mmvSorpMYCY.1776928504.1776929510.1776929538.2; bhs_cw=Vjgj5iQvG4y9b4mmvSorpMYCY.fEqBQgizcq.1776928505.1776929512.1776929538.2; _ce.seg.targeting=N4IgbgpgTgzglgewHYgFwEYA0ICGBjPAVwFtCAbHAFwgBMBlSqiNUPMuPAazQG0BdbADMEUYgH0YhAEbE4MeMl4CQABzgAPCGTERISSkuwQ8CYsWh4IOvQdT9sAcwQ5tJpJFiIkMQyDYdOWjE8Rl8cbwB3aCDJKEgAT19iHHUxCJFKAAsWECQSKWg0AAZsIigoCCQ8RNQQAFU6ABEQAF8W7GTKPEzaOggHc30ASRofO2VCJHNKAGFkGjhKLzHgdpBpuaQFpeQVtqA%3D%3D%3D; cebsp_=5; _ce.s=lcw~1776929538972~v~f0ee9c3992c5366e59ae6e7d4007d820b26702f2~vir~returning~lva~1776929519107~vpv~0~as~false~v11ls~2bb3df30-3ee4-11f1-8507-576121caf053~v11.cs~44156~v11.s~2bb3df30-3ee4-11f1-8507-576121caf053~v11.vs~f0ee9c3992c5366e59ae6e7d4007d820b26702f2~v11.fsvd~eyJub3RNb2RpZmllZFVybCI6Imh0dHBzOi8vd3d3LmNhcndhbGUuY29tLyIsInVybCI6ImNhcndhbGUuY29tIiwicmVmIjoiIiwidXRtIjpbXX0%3D~v11.sla~1776928513194~v11.ss~1776928513207~lcw~1776929538974; _ga_Z81QVQY510=GS2.1.s1776925185$o1$g1$t1776929541$j37$l0$h0',
    }

    params = {
        'maskingName': 'bmw',
        'cityId': '-1',
        'areaId': '-1',
        'platformId': '1',
    }

    params["maskingName"] = maskingName

    response = requests.get('https://www.carwale.com/api/makepagedata/', params=params, cookies=cookies, headers=headers)
    if response.status_code == 200:
        jsondata = (json.loads(response.text)).get("models")

        if jsondata:
            for eachmodel in jsondata:
                if eachmodel.get("offerDetails"):
                    newurl = urljoin(baseurl,eachmodel.get("offerDetails").get("Url"))
                    brandname = eachmodel.get("offerDetails").get("MakeName")
                    carname = eachmodel.get("offerDetails").get("MakeName") + " " +eachmodel.get("offerDetails").get("ModelName")
                    varientdata = {carname:process(newurl)}
                    
                    print(carname)
                    carmodelist.append({
                        "brandname" : brandname,
                        "carname" : carname,
                        "carlink" : newurl,
                        "varientdata": varientdata
                    })
                else:
                    newbaseurl = baseurl + maskingName+"-cars/"
                    carname = eachmodel.get("modelName")
                    newurl = urljoin(newbaseurl,eachmodel.get("modelMaskingName"))
                    varientdata = {carname:process(newurl)}
                    carmodelist.append({
                        "brandname" : eachmodel.get("makeName"),
                        "carname" : carname,
                        "carlink" : newurl,
                        "varientdata": varientdata
                        
                    })
        else:
            print(f"Error : {maskingName}")
    else:
        print(f"Error : {maskingName}")
        # caranswerlist.append(eachmodel.get("faqs"))



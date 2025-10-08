from domain.ewbDatamodel import ewbDatamodel
import logging

servicelogger_info = logging.getLogger("ClearTaxEWBServiceLogger")
servicelogger_error = logging.getLogger("ClearTaxEWBErrorLogger")

def is_valid_response(response):
    return response and isinstance(response, (list, tuple)) and len(response) >= 2

class ClearTaxEWBwithoutIRN:

    # Generate EWB
    @staticmethod
    def EWBwithoutIRN():
        try:
            Header_data = ewbDatamodel.getHeaderData()
            for row in Header_data:
                try:
                    documentNo = row[0]
                    ewbPayload = ewbDatamodel.preparedEWBNonIRNpayload(row)
                    # Clear Tax API Called
                    response = ewbDatamodel.executeClearTaxEWBapi(ewbPayload[0], ewbPayload[1]) 
                    if is_valid_response(response):
                        ewbDatamodel.saveResponse(response[0], response[1], ewbPayload[0], ewbPayload[1])
                    else:
                        servicelogger_info.warning(f"Failed to generate EWB for Document No: {documentNo}")
                except Exception as e:
                    message = str(e)
                    ewbDatamodel.payloadCreationEWBNonIRNexceptionFailureResponse(documentNo, message)
                    servicelogger_error.exception(f"\nException Occured in Payload Creation for generate EWB for Document No: {documentNo}\n ")  
        except Exception as e:
            servicelogger_error.exception("\nException Occured during EWB Without IRN Method:\n ")

    # Cancel E-Way Bill
    @staticmethod
    def cancelEWB():
        try:
            Header_data = ewbDatamodel.getCancelEWBHeaderData()
            for row in Header_data:
                try:
                    ewbNo = row[0]
                    cancelEwbpayload = ewbDatamodel.preparedCancelEWBpayload(row)
                    # Clear Tax API Called
                    response = ewbDatamodel.executeCancelEWBClearTaxEWBapi(cancelEwbpayload[0], cancelEwbpayload[1])
                    if is_valid_response(response):
                        ewbDatamodel.cancelEWBsaveResponse(response[0], response[1], cancelEwbpayload[0], cancelEwbpayload[2])
                    else:
                        servicelogger_info.warning(f"Failed to cancel EWB for EWB No: {ewbNo}")
                except Exception as e:
                    message = str(e)
                    ewbDatamodel.payloadCreationCancelEWBNonIRNexceptionFailureResponse(ewbNo, message)
                    servicelogger_error.exception(f"\nException Occured in Payload Creation for Cancel EWB for EWB No: {cancelEwbpayload[2]}\n ")
        except Exception as e:
            servicelogger_error.exception("\nException Occured in Payload Creation for Cancel EWB :\n ")

    # Update E-Way Bill
    @staticmethod
    def updateEWB():
        try:
            Header_date = ewbDatamodel.getUpdateEWBHeaderData()
            for row in Header_date:
                try:
                    ewbNo = row[0]
                    updateEWBpayload = ewbDatamodel.preparedUpdateEWbPayload(row)
                    # Clear Tax API Called
                    response = ewbDatamodel.executeUpdateEWBClearTaxEWBapi(updateEWBpayload[0], updateEWBpayload[1])
                    if is_valid_response(response):
                        ewbDatamodel.saveResponseUpdateEWB(response[0], response[1], updateEWBpayload[0], updateEWBpayload[2], updateEWBpayload[1], updateEWBpayload[3])
                    else:
                        servicelogger_info.warning(f"Failed to update EWB for EWB No: {ewbNo}")
                except Exception as e:
                    message = str(e)
                    ewbDatamodel.payloadCreationUpdateEWBNonIRNexceptionFailureResponse(ewbNo, message)
                    servicelogger_error.exception(f"\nException Occured in Payload Creation for Update EWB for EWB No: {updateEWBpayload[2]}\n ")
        except Exception as e:
            servicelogger_error.exception("\nException Occured in Payload Creation for update EWB :\n ")


## changes 
## added @staticmethod decorator to methods
## added exception handling for each method
# response = ewbDatamodel.executeUpdateEWBClearTaxEWBapi(updateEWBpayload[0], updateEWBpayload[1])
#                     if response is not None:
#                         ewbDatamodel.saveResponseUpdateEWB(response[0], response[1], updateEWBpayload[0], updateEWBpayload[2], updateEWBpayload[1], updateEWBpayload[3])
#                     else:
#                         servicelogger_info.warning(f"Failed to update EWB for EWB No: {ewbNo}")
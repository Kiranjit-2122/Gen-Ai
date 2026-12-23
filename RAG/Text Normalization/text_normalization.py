import re

class TextNormalization:
    def __int__(self,data):
        if type(data)==str:
            self.data = data
        else:
            print('Invalid data type')
            exit()

    def remove_html_tags(self)->str:
        self.data = re.sub(r'</?[a-zA-Z0-9]+>','',self.data)

    def remove_urls(self)->str:
        self.data = re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z]{2,}','',self.data)

    def lowercase(self)->str:
        self.data = self.data.lower().strip()

    def expand_contractions(self)->str:
        import contractions
        self.data = contractions.fix(self.data)

    def handling_emojis(self)->str:
        import emoji
        try:
            option = int(input(
                '''
                    select option
                    Remove Emojis - Option 1
                    text Emojis - Option 2
                '''
            ))
            if option ==1:
                self.data = emoji.replace_emoji(self.data,'')
            elif option==2:
                self.data = emoji.demojize(self.data)
            else:
                raise ValueError('Invalid Option')
        except Exception as e:
            print(f'Error : {e}')

    def correct_spelling(self)->str:
        from textblob import TextBlob
        self.data = str(TextBlob(self.data).correct())


    def remove_duplicate_contents(self)->str:
    # contents = self.data.split('.')
        data = []
        for sentence in self.data.split('\n\n'):
            if sentence not in data:
                data.append(sentence)
        self.data = ' '.join(data)

    def remove_punctions(self)->str:
        import string,re
        punc = string.punctuation
        self.data = re.sub(f'[{punc}]',' ',self.data)

    def remove_whitespace(self)->str:
        self.data = re.sub(r'\s+',' ',self.data )

    def tokenize(self)->str:
        import nltk,spacy
        nltk.download('punkt')
        from nltk.tokenize import word_tokenize
        self.data = word_tokenize(self.data)
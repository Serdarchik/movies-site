from django.db import models


class Movies(models.Model):
    title = models.CharField('Название видео', max_length=50)
    anons = models.CharField('Анонс', max_length=250)
    text = models.TextField('Полное описание видео')
    img = models.ImageField('Изображение', upload_to='static/main/Media/Image/News/', default='no image', blank=True)


#ссылка на кп (парсинг оценка кп, оценка пользователей на сайфте, год, страна, режисер, длительность, сюжет, роли, вид видео, жанр, возрастное ограничение)
#постер
#путь к видео на сервере (обработанное качество)
#путь к видео на sftp (наилучее качество)



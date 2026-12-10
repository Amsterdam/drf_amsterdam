"""Test models."""
from django.contrib.gis.db import models
from django.contrib.gis.db.models import PointField


class WeatherStation(models.Model):
    number = models.IntegerField(unique=True)

    centroid = models.PointField(name='centroid', srid=4326)
    centroid_rd = models.PointField(name='centroid_rd', srid=28992)

    def __str__(self):
        return 'DISPLAY FIELD CONTENT'


class TemperatureRecord(models.Model):
    class Meta:
        unique_together = ('station', 'date')

    station = models.ForeignKey(WeatherStation, on_delete=models.CASCADE)
    date = models.DateField()
    temperature = models.DecimalField(decimal_places=3, max_digits=6)


class SimpleModel(models.Model):
    name = models.CharField(max_length=25)
    age = models.IntegerField()
    sign = models.CharField(max_length=25)


class Person(models.Model):
    name = models.CharField(max_length=255)


class Thing(models.Model):
    name = models.CharField(max_length=128)
    person = models.ForeignKey(Person, related_name='things', on_delete=models.DO_NOTHING)


class Location(models.Model):
    geometrie = PointField(srid=28992)

import { Component, OnInit } from '@angular/core';

import { AnalyticsService } from '../../services/analytics.service';

import { EChartOption } from 'echarts';

@Component({
  selector: 'app-charts',
  templateUrl: './charts.component.html',
  styleUrls: ['./charts.component.css']
})
export class ChartsComponent implements OnInit {
  chartOption: EChartOption = {};
  paises = [];

  constructor(private analytics: AnalyticsService) { }

  ngOnInit(): void {
    // This function runs every 3 seconds.
    setInterval(_ => this.consultarAnalytics(), 3000);
  }

  consultarAnalytics() {
    this.analytics.getAnalytics().subscribe(
      res => {
        console.log(res);

        this.paises = res.paisesUsuarios;

        this.chartOption = {
          title: {
            text: 'Comparación de Visitas a la Página',
            textStyle: {
              fontSize: 22,
              color: '#373B44'
            },
            subtext: `Total de Visitas: ${res.totalVisitas}`,
            subtextStyle: {
              fontSize: 18,
              color: '#4286F4'
            },
            left: 'center'
          },
          tooltip: {
            trigger: 'item',
            formatter: '{a} <br/>{b} : {c} ({d}%)'
          },
          legend: {
            orient: 'vertical',
            left: 'left',
            data: ['Únicas', 'Recurrentes']
          },
          series: [
            {
              name: 'Visitas',
              type: 'pie',
              radius: '55%',
              center: ['50%', '60%'],
              data: [
                {
                  value: res.totalVisitasUnicas,
                  name: 'Únicas',
                  itemStyle: { color: '#373B44' }
                },
                {
                  value: res.totalVisitas - res.totalVisitasUnicas,
                  name: 'Recurrentes',
                  itemStyle: { color: '#4286F4' }
                }
              ],
              emphasis: {
                itemStyle: {
                  shadowBlur: 10,
                  shadowOffsetX: 0,
                  shadowColor: 'rgba(0, 0, 0, 0.5)'
                }
              }
            }
          ]
        };
      },
      error => console.log(error)
    );
  }

}

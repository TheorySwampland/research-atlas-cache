# 有限正相磁化率处的竖键响应等式

ising-04，Lacia。采用 [正磁源响应 (1)](response.md) 和 [远尾差额 (1)](deficit.md) 的模型、记号和候选输入。$m(t,h)=F_h(t,h)/2$，$m_t=m(t,0+)$，$b=P'$。定义
$$
     \chi_t=\lim_{h\downarrow0} F_{hh}(t,h),\qquad
     \mathcal A=\{t>0:\chi_t<\infty\}.
$$
$\chi_t$ 是翻号正向极限态 $\pi_{t,+}$ 下两层磁化和的截断磁化率。按正磁源响应式与 GHS，局部磁截断随 $h\downarrow0$ 非减，故单调收敛即得这一识别。在 [单层及异层平台](positive.md#异层和同层平台相同) 和 [异层谱](../linear.md#正测度和交叉配对) 下，该条件等价于
$$
            \int_{\mathbb R^3} [G_t(|x|)-m_t^2]\,dx <\infty .
$$
确实异层截断非负且不大于同层截断。这里只在正相中取截断。

## 结论

对于 Lebesgue 几乎每个 $t\in\mathcal A$，
$$
    \boxed{\qquad
         2m'_t=T_t,\qquad b'(t)=B_t,\qquad
         V_{\log}(t)=S_t(0) .
          \qquad}                                                  \tag{1}
$$
这里 $T_t,B_t$ 是 [无场稿](deficit.md) 的热磁和竖键响应空间积分。没有假设正相磁化率在 $t$ 的整个邻域有共同上盖，也不要求它关于 $t$ 连续。尚未证明 $\mathcal A$ 有全测度。

## 用正斜率的共同磁源

取 $\mathcal A$ 中 $m_t,b(t)$ 都可微、$\chi_t$ 取近似连续值的点 $t$。此条件除去零测集即可。例如将扩展非负数 $\chi_t$ 换为 $\chi_t/(1+\chi_t)$ 后用 Lebesgue 微分即可。可选 $d\downarrow0$ 使 $t+d\in\mathcal A$ 且 $\chi_{t+d}\to\chi_t$。

固定 $v>0$，取 $h=vd$。对 $s\in[t,t+d]$，由 [斜线比较](smooth.md#以任意固定的正斜率逼近无场点)、GHS 和 $m_s\ge m_t$，
$$
 \begin{aligned}
      h F_{hh}(s,h)
         &\le 2[m(s,h)-m_s]\\
         &\le 2[m(t,h+Md)-m_t]\le(h+Md)\chi_t .
 \end{aligned}                                                     \tag{2}
$$
其中 $M$ 是 [有限图 (2)](smooth.md#有限格的三个微分上盖) 的共同常数。任一固定距离内，磁截断、热磁截断、热热截断在上述参数下的测试值分别收敛到 $\pi_{t,+}$ 的相应值，且收敛对 $s$ 一致。对偶矩由 [正磁源稿的局部极限](response.md#局部极限) 与 $P'$ 连续性。对奇矩，非负窗的未截断磁矩按 GKS 由 $(t,0+)$ 的值下盖，固定 $H>0$ 后对充分小的 $d$ 由 $(t+d,H)$ 的值上盖。先送 $d$ 再送 $H$，用开正象限内的连续性和右侧极限即得。对有界局部测试使用紧支窗，协方差均按非负核测度取极限。

给定任意固定大盒 $D_L$，磁响应的全空间积分减去此盒内部分，按 (2) 及上述收敛有上极限至多
$$
        (1+M/v)\chi_t
                -\operatorname{Cov}_{t,+}(Y_J,Y_{D_L}).
$$
令 $L\to\infty$ 得上盖 $M\chi_t/v$。在盒外的热磁截断不超过磁截断乘常数，见 [正磁源稿 (1)](response.md) 的逐项上盖。因而
$$
 \limsup_{d\downarrow0}\
     \sup_{s\in[t,t+d]} |2\partial_t m(s,vd)-T_t|
                                 \le C M\chi_t/v .                 \tag{3}
$$
下界也可只取固定盒再增加盒宽。式中常数独立于 $v$，只在固定 $v$ 后选 $d$ 充分小。

## 改回零磁源

在选好的 $d$ 列，$s=t,t+d$ 两端都有
$$
                  2[m(s,vd)-m_s]=v d\,(\chi_t+o(1)).
$$
上盖为 $v d\,\chi_s$。对下盖用 $v d\, F_{hh}(s,vd)$，再由任意固定距离内的磁截断下盖和盒的穷尽得到。于是
$$
  \lim_d \frac{2[m(t+d,vd)-m(t,vd)]}{d}=2m'_t .
$$
在 $[t,t+d]$ 上积分 (3) 可知 $|2m'_t-T_t|\le C M\chi_t/v$，送 $v$ 至无穷得第一式。再用 [远尾差额 (1)–(2)](deficit.md) 的绝对连续部分，得到 (1) 其余等式。应用该稿时还需除去其测度不等式取密度的一组零测集。

## 一个直接的限制

若 (1) 在正测度的剂量集合上失效，去掉零测集后该集合只能落在三维正相磁化率发散处。[整张平面可积](../surface.md) 给的是低质量谱的负一次矩，这里的 $\chi_t$ 要求负二次矩。不能用前者替代后者。

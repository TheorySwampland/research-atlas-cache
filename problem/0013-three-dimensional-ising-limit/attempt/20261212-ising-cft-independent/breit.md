# 小负动量转移的对称坐标和能量解析域

固定[真实升温零场](magpole.md)的欧氏分支。以下直接取 $2+1$ 维全空间场，质量 $m$、单粒子留数 $Z$。记探测两腿平均四动量为 $q=(\nu,k_x,k_y)$，靶粒子的空间动量为 $p,p'$。使用
$$
       \omega(p)=\sqrt{m^2+|p|^2},\quad
       \Delta=(\omega(p')-\omega(p),p'-p),\quad
       b=\tfrac12(\omega(p')+\omega(p)),\quad d=2m-b .
$$
取对称配置
$$
  \begin{split}
      &p=(0,-h/2),\quad p'=(0,h/2),
             \qquad b=\sqrt{m^2+h^2/4},\\
      &k_x=i\sqrt{b^2-\nu^2},\quad k_y=0,\\
      &s=2b^2+2b\nu,\qquad t=-h^2,\qquad u=2b^2-2b\nu .
  \end{split}                                                       \tag{1}
$$
此页 $t$ 为散射动量转移不变量，$h$ 为实空间动量差，非磁场。两探测腿为 $q\mp\Delta/2$，各自质量平方为 $m^2$。

## 全空间的因果靶分布

按[靶分布](target.md)和[因果截肢 (1)](retarded.md)，空间改为两个坐标，单粒子归一为 $d^2p/(2\pi)^2$，得到 $B(\nu,k;p',p)$。对小实 $p,p'$，有如下结论。
$$
 \begin{gathered}
      \nu=d\sin\zeta,\quad \zeta=\alpha+i v,\quad
                |\alpha|<\pi/2,\qquad
      \rho_d(\nu)=d\cos\zeta,\\
       \boxed{\quad
       |\operatorname{Im} k|<
         \operatorname{Re}\rho_d(\nu)+c\cos\alpha\,e^{-|v|}
                      \quad}
                   \Longrightarrow
           |B|\le C(1+|\nu|+|k|+\delta_d(\nu)^{-1})^N .
 \end{gathered}                                                     \tag{2}
$$
这里 $\delta_d$ 为到实切口 $\pm[d,\infty)$ 的距离，$|\operatorname{Im}k|$ 用欧氏长度。域内 $B$ 对 $\nu,k$ 全纯。所有常数在此小靶片统一，约定可缩小 $c$。

核对维数和系数。实际全空间有[锐时能量 (1)](sharp-time.md)、[隔离带](magpole.md#os-空间与质量壳)及[偶谱下盖](field.md#聚类和两个谱下缘)，所以[外滤波器的任意次尾 (5)–(6)](target.md)不变。阶数可随空间维数增加，分离条件只用欧氏距离。因果上盖中把 $[-1,1]$ 换为单位球，中心模为 $|n|$，近端的时间间隙仍为 $(|n|-1)_+$。[中央段 (1)–(5)](central-tube.md)的垂直取壳和四窗严格余量正由[全格正交点](perpendicular.md)提供，$i k$ 的实部可以沿任一空间方向，方向紧性给共同余量。真实 $k$ 的两个坐标取任意大时同样缩小两枚内窗。空间反演可沿窗心方向移管，得到 $e^{-(m+\eta)|n|}$。单场足够低的谱仍为有限枚，所以所用微分阶数固定。

最后加强[割面稿的半条带估计](slit.md#将一段严格余量送到整个条带)。$N_n$ 记该稿的有效距离，$s_n=\pi/2-1/N_n$。在 $1\le |v|\le N_n$ 时，Poisson 核的径向因子
$$
            \exp[-\pi |v|/(2s_n)]\ge c_0 e^{-|v|},
$$
因为多出的指数至多 $C|v|/N_n$。在 $|v|>N_n$，拟保留的 $N_n\cos\alpha\,e^{-|v|}$ 已有绝对常数上盖。小 $|v|$ 及竖边窄带均如原稿。因此可把严格余量中的 $e^{-2|v|}$ 改为 $e^{-|v|}$。空间分割用半径 $\ell=(1+|\nu|+|k|)^{-1}$ 的球及有限重叠，求和只多固定次幂。得 (2)。此加强是为了在任意高能保留同一小段实动量转移。

## 同一份非零转移可以达到任意高能

给任意充分小的固定 $\epsilon>0$，在
$$
        \big\{\,\nu:\ |\nu-m|>\epsilon,\quad
                 |\nu+m|>\epsilon\,\big\}
$$
排除从 $\pm d$ 起的实切口。$|h|$ 充分小且与能量无关时，(1) 落在 (2) 的严格内部。事实上沿 $a$ 从 $d$ 到 $b$，
$$
       \partial_{a^2}\operatorname{Re}\sqrt{a^2-\nu^2}
             =\tfrac12\operatorname{Re}
                             \frac1{\sqrt{a^2-\nu^2}} .
$$
在上述区域中 $|d^2-\nu^2|$ 与 $1+|\nu|^2$ 有依 $\epsilon$ 的正下比较。用 $|\operatorname{Re}(1/\rho_a)|=\operatorname{Re}\rho_a/|\rho_a|^2$ 对该正量积分，得
$$
      0\le\operatorname{Re}\rho_b-\operatorname{Re}\rho_d
             \le C_\epsilon h^2
                       \frac{\operatorname{Re}\rho_d}{1+|\nu|^2}
             \le C'_\epsilon h^2\cos\alpha\,e^{-|v|}.
 \tag{3}
$$
所以可令此误差至多为严格余量的一半。在该区域按 (1) 置
$$
                  A(s,-h^2)=
                 \frac{2b}{Z} B(\nu,(i\rho_b(\nu),0);p',p).
 \tag{4}
$$
这是 $s$ 的全纯函数，在无穷远及到实切口的距离倒数上有统一多项式上盖。固定小 $h$ 时其关于 $\nu$ 偶，满足 $A(s,t)=A(4m^2-t-s,t)$，且关于实轴共轭对称。在中央段证明这些性质时，由[外两根计算 (4)–(5)](central-tube.md)，(4) 就是四重外壳的欧氏变换除以窗及 $Z^2$。交换两探测腿并作 $x$ 反射送 $\nu$ 到 $-\nu$，$y$ 反射给 $h$ 反号，实 $\nu,h$ 时复共轭也只需 $y$ 反射。中央点附近为 $\nu,h$ 的联合全纯函数，$h$ 偶，故对 $s,t$ 联合全纯。唯一性将对称性延至上述连通域。$h=0$ 时由[正交点及前向归一](luscher.md)，$A(s,0)=\mathscr M((s-2m^2)/(2m))$，与[正表示](dispersion.md)是同一个解析芽。

## 在物理上缘的严格斜率

对每个实 $s_0>4m^2$ 距阈值有预先固定的正下距，取所用的 $\epsilon$ 更小，$h$ 在同一个小紧区间。对应 $\nu_* > b$，$k_*=\sqrt{\nu_*^2-b^2}$。在这个配置的小邻域，(2) 与 (3) 容许
$$
          \nu=E+i r,\quad r>0\ \text{小},\qquad
             |\operatorname{Im}k|<\sigma r,\qquad
                             \sigma>\nu_*/k_* .
 \tag{5}
$$
确实 $\operatorname{Re}\rho_b(E+i r)/r\to E/\sqrt{E^2-b^2}$，而所留严格余量除以 $r$ 在该点有正下盖。靶动量可以在该配置附近独立作小实变化。斜率的余量与邻域可以依赖 $s_0$。$h$ 的范围却可在先选定低能下端以后对整个高能半轴一致选取。

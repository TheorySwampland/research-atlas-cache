# 同一轨道权下的三个法向矩与边界系数

假设 Comparator C 失败，并取[单迹稿 (1)](weight.md)的同一份 $\mu$。以下用该稿的候选输入、[全高度二次矩](moment.md)、[射线交换](ray.md)、[单层估计](smooth.md)和[角向公式 (1)](angle.md)。本页把轨道权稿中的上盖写作 $d_*(X)$，以免与动量曲线 $D$ 混淆。$B_X(t,|z|)$ 表一枚正高度应力迹先作水平积分、再配两枚真面法向通量所得的核。用 $\langle f,B_X(t)\rangle$ 表二维面积配对，$f$ 是支撑离零正距的光滑紧支函数。常数 $c_X$ 为[单层稿 (6)](smooth.md)的低动量系数。置
$$
        \bar c=\int c_X\,d\mu(X),\qquad
        \bar\ell(r)=\int\ell_X(r)\,d\mu(X)
$$
其中 $\ell_X$ 是[角向稿 (1)](angle.md)的有限差。以下积分均不要求 $\mu$ 总质量有限。

## 结论

存在实常数 $a_0,a_1,a_2$，使得对 $j=0,1,2$，
$$
 \boxed{\begin{aligned}
      \int d\mu(X)\int_0^\infty t^j\langle f,B_X(t)\rangle\,dt
         &=a_j\int_{\mathbb R^2}f(z)|z|^{j-6}\,d^2z,\\
      a_0&=32\bar c/\pi,\qquad a_1=-9\bar\ell(1)/(2\pi),
                                  \qquad a_2=-1/6 .
 \end{aligned}}                                                     \tag{1}
$$
三式都在**先积两平面位置并测试后**对高度和轨道绝对收敛。$a_2$ 的计算已见[全高度稿 (2)](moment.md)，有更强的联合绝对收敛。前两项是在同一平均下，分别对[单层稿 (2)](smooth.md)中 $-H'(0+)$、$H(0)$ 取值。具体代入 $f(z)=\int f_1(y)f_2(y+z)\,d^2y$ 即可。

逐条切线上还成立下式，右端按光滑同心截断，近零端绝对收敛，
$$
       \boxed{\displaystyle
          64 c_X=\lim_{R\to\infty}
             \int |z|^4\chi(z/R)B_X(1,|z|)\,d^2z .}                 \tag{2}
$$
$\chi$ 光滑紧支径向，在单位盘恒一。$a_0,a_1$ 尚未定号。不能在 $\bar\ell$ 的角向公式内把两项范数分别对 $\mu$ 积分。

## 可积上盖

在[单层稿 (3)](smooth.md)对 $I=\Theta$ 用[单迹稿 (3)](weight.md)的代表，可从每枚高度一的小格读数提出 $C d_*(X)$，余下仍是上确界统一的翻号偶局部读数。因此该稿 (4)–(6) 对迹的所有常数都有同一因子，特别 $|c_X|\le C d_*(X)$。射线曲线 $D$ 与 $D'$ 则用原来的一致上盖。从而该稿 (1) 的右端可加因子 $C d_*(\sigma_{\log t}X)$，大高度一行亦由[全高度稿 (3)](moment.md)得到。由 $\int d_*\,d\mu<\infty$ 及不变性，(1) 左侧的绝对收敛成立。这里只用了内积和标量系数的可测性，可先取固定环带、固定高度及可数差商，见[单迹稿末段](weight.md)。

写 $\bar B(1)=\int B_X(1)\,d\mu(X)$，按离零紧环带上的密度定义。在 $z$ 的半径 $R$ 环带取固定形状的光滑权 $w(z/R)$。对 $0\le j\le2$，
$$
 \int d\mu(X)
  \left|\left\langle w(\cdot/R)|\cdot|^{4-j}, B_X(1)\right\rangle\right|
       \lesssim_w
        \begin{cases}
             R^{2+\epsilon-j},& R\le1,\\
             R^{-j-\delta},& R>1 .
        \end{cases}                                                 \tag{3}
$$
即分别用高度大和高度小的上盖。故在每个这样的权的二幂分割上，定义
$$
              a_j=(2\pi)^{-1}
                     \langle |\cdot|^{4-j},\bar B(1)\rangle .
$$
值与分割无关，只需在比较两种分割时先分到公共相交档。对任意外端平滑截断也给相同极限。

根据相似换元及不变性，(1) 第一行左侧可写为
$$
           \int_0^\infty t^{j-5}
                     \langle f(t\,\cdot),\bar B(1)\rangle\,dt .
$$
先把 $\bar B(1)$ 局限在固定的紧环带，再求和。$|z|\asymp R$ 时只有 $t\asymp_f 1/R$ 有贡献，环带尺度导数一致，故每档高度积分绝对值由 (3) 右端控制。利用径向性先取 $f$ 的角平均，再以 $s=t|z|$ 积分，得 (1) 第一行和 $a_j$ 的上述定义。这里无需假定 $\bar B(1)$ 在无穷远带绝对值的四次矩存在。

## 低动量 Taylor 项

由[射线稿 (5)](ray.md)在 $p=0$ 取第二槽为 $V_1(0)$，第一槽用 $q e$，对 $q>0$，
$$
       -q^{-2}\langle D(qe),V_1(0)\rangle
          = \int \frac{\cos(q e\cdot z)-1+(q e\cdot z)^2/2}{q^4}
                                                 B_X(1,|z|)\,d^2z .
                                                                    \tag{4}
$$
左端由[单层稿 (6)](smooth.md)趋于 $c_X$。右端在 $qR\le1$ 的环带内，权除以 $R^4$ 的各固定阶尺度导数一致有界，故可用 (3) 的逐切线版本。对 $qR>1$ 的环带不能将快速振荡的权当成导数有界。以下直接使用[单层稿 (7)](smooth.md)中已消去四阶多项式的估计。写
$$
     L(k)=|k|^2\langle D(k),V_1(0)\rangle+c_X|k|^4,\qquad
              |L(k)|\le C d_*(X)|k|^{4+\delta}.
$$
若 $w$ 是单位环带的固定光滑权，对 $w(z/R)e^{iq e\cdot z}$ 用该 Fourier 表达，得
$$
   \left|\left\langle w(\cdot/R)e^{iq e\cdot(\cdot)},B_X(1)\right\rangle\right|
             \lesssim_w d_*(X)(R^{-1}+q)^{4+\delta}.
$$
这对单个远环给出 $O(d_* q^\delta)$，尚不能逐环求和。另由[全高度稿 (3)](moment.md)，对 $R>1$ 有绝对值上盖 $C d_*(X)R^{-5/2}$。因此 $1/q<R\le q^{-2}$ 的二幂档合计在 (4) 中只付 $O(d_*q^\delta(1+|\log q|))$，$R>q^{-2}$ 的总费用至多 $O(d_* q)$。常数和二次的非振荡多项式尾用 (3) 即可。由此右侧趋于 $\langle(e\cdot z)^4/24,B_X(1)\rangle$。角平均系数 $(3/8)/24=1/64$，证 (2) 及 $a_0$ 的值。

## 零高度角向差

取 $p=r e$，记 $b_p(z)=\cos(p\cdot z)-1+(p\cdot z)^2/2$。由[单点能量稿 (1)](gram.md)及[射线稿 (5)](ray.md)，
$$
       \langle D(p),Q_t\rangle
           =-r^{-2}\int_t^\infty(s-t)
                                   \langle b_p,B_X(s)\rangle\,ds . \tag{5}
$$
先在每枚有限环带作配对，再按[射线稿 (1)](ray.md)的范数和撤去环带，即可对每个固定 $t>0$ 得此式。为传到 $\mu$ 及 $t\downarrow0$，用下列两种分别处理小半径与大半径的估计。

* 在 $R\le1/r$，$b_p$ 的固定阶尺度导数均为 $O((rR)^4)$。将[单层稿 (1)](smooth.md)的可积版本乘 $s$ 后积分，费用 $O((rR)^4 R^{-3})$。
* 在 $R>1/r$，非振荡项同理，费用 $O((rR)^2 R^{-3})$。对振荡项改用能量范数和水平波的绝对上盖相拼。记 $w$ 为单位环带的光滑分割，则[单点能量稿 (8)](gram.md)及[单迹稿 (3)](weight.md)给
$$
 \left|\left\langle w(\cdot/R)e^{ip\cdot(\cdot)}, B_X(s)\right\rangle\right|
        \lesssim d_*(\sigma_{\log s}X)
               R^{-5/2}(1+rR)s^{-5/2}.
$$
这不足以在小高度积分。改在 $s\le 1/r$ 沿用 (4) 证明中 Fourier 估计的尺度换元，并与[全高度稿 (3)](moment.md)取小，得同一左侧至多
$$
          C d_*(\sigma_{\log s}X)
                 \min\{s^{-1+\delta}r^{4+\delta},s^{-5/2}R^{-5/2}\}.
$$
取加权几何平均，第二项的权重为 $1/2$，乘 $s$ 后在零端可积，并在 $R$ 上留下 $R^{-5/4}$ 的可和尾。$s>1/r$ 用前一条能量上盖即可。

这些估计先对水平测试后的标量取绝对值，再对 $s$ 和 $\mu$ 积分并求和。因此 (5) 在 $\mu$ 下 $L^1$ 收敛到 $t=0$ 的右侧，而逐点极限正是[角向稿 (1)](angle.md)的 $\ell_X(r)$。对 (5) 各档用 (1) 第一行已经证明的 $j=1$ 情形，得
$$
     \bar\ell(r)
          =-a_1 r^{-2}\int b_p(z)|z|^{-5}\,d^2z
          =-\tfrac{2\pi}{9}a_1 r .
$$
最后一步把 $e$ 取为第一轴，先积第二坐标给 $(4/3)|z_1|^{-4}$，再用两次分部积分及 $\int_{\mathbb R}(1-\cos x)x^{-2}dx=\pi$。证 (1)。

本页只把三个空间幂核及其系数在同一轨道平均下联系起来。尚无证据使 $a_0$ 或 $a_1$ 迫使 $a_2$ 改号，亦没有从同一切线的反射正性得出三个数构成正矩序列。

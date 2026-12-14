# 单壁磁化的体迹矩与三点宽度

## 1　一个没有局部减项的体迹

取[单壁位移](dfield.md)、[混高三点](dmixed.md)、[转动小圈](dlrotation.md)、[应力边值](dlstress.md)及各自候选输入。固定任一实际体磁切线 $X$，壁全正，$t>0$，$u=(0,t)$，记
$$
 \begin{split}
 H_t(x)&=\kappa_+(D_0,\phi(x,t)),\quad m(t)=E_+\phi(u),\quad
 b(t)=-m'(t)=\int H_t(x)\,d^2x,\\
 P_t(v,x)&=-\kappa_+(D_0,D_v,\phi(x,t)),\quad
 M(t)=\int |x|^2H_t(x)\,d^2x,\quad
 U(t)=\tfrac12\iint |v|^2 P_t(v,x)\,d^2v\,d^2x .
 \end{split}
$$
$D_v$ 指单壁位移。$\Theta$ 是[体迹稿](eltrace.md)相同的真空应力之迹。以下为纸面候选。两条恒等式为
$$
 \boxed{\begin{split}
   \mathcal V(t)&=2\int_{z>0}(z-t)\kappa_+(\Theta(y,z),\phi(u))\,d^2y\,dz
                          =t^2b(t)-M(t),\\
   M'(t)+2t b(t)&=U(t).
 \end{split}}                                                       \tag{1}
$$
第一条积分按光滑分片解释，连通配对在壁端、无穷远及体点三个地方均不需局部减项。第二条只用严格正三点核。特别有
$$
   M(t)\asymp t g_X(t),\qquad U(t)\asymp m(t)\asymp g_X(t),\qquad
   \mathcal V(t)=t^2 b(t)+2\int_0^t h b(h)\,dh-\int_0^t U(h)\,dh .    \tag{2}
$$
与[压力的尺度方向](eltrace.md)相比，这里只需一堵正壁，体探针是原模型的一枚磁点。若 $X$ 是实际伸缩固定端，则[固定端公式 (2)](dboundary.md)给 $\mathcal V=0$，且磁维数为 $d$ 时 $U(t)=(3-d)t b(t)$。

## 2　体点与三个积分端

[混高三点 (1)](dmixed.md)中两枚壁根取第一内层，在第三枚高度 $t$ 的单位下，将前两根各乘 $\kappa R^3$ 后送格极限，给出
$$
  P_t(v,x)\asymp
    \frac{t^3g_X(t)}{|v|^3(t+|x|)^3(t+|x-v|)^3}.                  \tag{3}
$$
具体若最近对为两枚壁根，距离记 $r$，远距记 $L$，则两低根分别给 $r^{-3}$，共同传递付 $(r/L)^3$，体根给 $g_X(t)(t/L)^3$；若最近对含体根，仍有 $r\gtrsim t$，近对给 $r^{-3}g_X(t)(t/r)^3$，再付 $(r/L)^3 L^{-3}$。两种都是 (3)，常数吸收固定高度第一层的归一化。对 $x$ 积分，两个平移核 $(t+|x|)^{-3}$ 的卷积可比于 $t^{-1}(t+|v|)^{-3}$，由离两中心较近的一侧分别上估及一个半径 $ct$ 的盘下估。故 $U\asymp g_X(t)$，近零和无穷的幂都严格可积。$M$ 的界由[位移场 (1)](dfield.md)直接积分。

对 $u$ 取二次速度
$$
         V(y,z)=(2(z-t)y,\,(z-t)^2-|y|^2),\qquad
                            e(V)=2(z-t)\mathbf1 .
$$
对 $V$ 乘以去掉 $u$ 的半径 $r$ 小球及半径 $L$ 外部的光滑截止，用[边值公式 (4)](dlstress.md)与一枚体磁点配对。先取固定缓冲磁窗再缩到点。小圈上应变大小 $O(r)$，$k$ 阶导数为 $O_k(r^{1-k})$。用固定个尺度 $cr$ 的清洁应力代表与中心体磁点互离投影，每档至多 $C r g_X(r)$。由滑动幂上指数 $\beta<1$，小圈贡献趋零，近点各档可和。这里需要体磁点单位，没有把磁点当作有界随机变量。

靠壁但远离 $u$ 的任意固定紧区，每高度 $h$ 档按[应力边值第 2 节](dlstress.md)至多 $O_t(h)$。在大半径 $L\gg t$ 环带，应变连同截止项为 $O(L)$。高度 $h\lesssim L$ 的一档有 $O((L/h)^2)$ 份清洁代表，各居中并外传付 $C(h/L)^3$；体点也先在高度尺度预测再外传，付 $C g_X(t)(t/L)^3$。两侧用小常数倍 $L$ 的互离区域。故整档至多 $C g_X(t)t^3 L^{-2}h/L$，求和可去大圈。壁上速度为 $t^2-|y|^2$，与 $H_t$ 的乘积绝对可积。得到 (1) 第一式。

## 3　一次转动和两枚壁根交换

由[转动小圈第 3–4 节](dlrotation.md)，只在原点放一个壁根，另有一枚体点，围绕原点转动。该稿的奇性消除与小圈上盖不依赖其反设；此处保留径向主值。于是
$$
       (x_i\partial_t-t\partial_{x_i})H_t(x)
        =\lim_{\epsilon\downarrow0}
              \int [1-\chi_\epsilon(v)]v_i P_t(v,x)\,d^2v .
$$
$\chi_\epsilon$ 为原点的光滑径向截止，大圈由 (3) 可去。此处只有一堵壁，右侧系数是双壁情形的一半。乘以紧支光滑 $\psi(x)$ 积分，按 $(v,x)\mapsto(-v,x-v)$ 交换两根，得
$$
 \begin{split}
  \partial_t\int x_i\psi(x)H_t(x)\,d^2x
             +t\int \partial_i\psi(x)H_t(x)\,d^2x
       =\tfrac12\iint v_i[\psi(x)-\psi(x-v)]P_t(v,x)\,d^2v\,d^2x .
 \end{split}                                                       \tag{4}
$$
由 (3)，右边对 Lipschitz 常数有一致支配。取 $\psi=x_i$ 乘大盘截止，再沿两个方向求和。可先在 $t$ 的分布意义撤去大盘，$U,b$ 由分离连续性和 (3) 连续，故得到逐点 (1) 第二式。$M(t)\to0$ 当 $t\downarrow0$，由 $\beta<1$，故 (2) 末式也成立。特别每个高度均有
$$
     \int_0^t U(h)\,dh-2\int_0^t h b(h)\,dh\asymp t g_X(t)>0 .
$$

## 4　尺度平均下必须消去的符号

归一量取
$$
        D(t)=\frac{t b(t)}{m(t)},\qquad
        Y(t)=\frac{M(t)}{t m(t)},\qquad
        Z(t)=\frac{\mathcal V(t)}{M(t)}=\frac{D(t)}{Y(t)}-1.
$$
这三个量和 $tU(t)/M(t)$ 均随 $X[t]$ 换尺、磁单位消去。$D,Y$ 一致有正上下盖。记 $\langle\cdot\rangle_{a,b}$ 为对数区间平均，$\ell=\log(b/a)$，$\bar d=\log(m(a)/m(b))/\ell$。则
$$
 \boxed{\begin{split}
   \left\langle\frac{t U(t)-2t^2 b(t)}{M(t)}\right\rangle_{a,b}
           &=1-\bar d+O(\ell^{-1}),\\
      2\langle Z\rangle_{a,b}
           &=\left\langle\frac{t U(t)}{M(t)}\right\rangle_{a,b}
                               -3+\bar d+O(\ell^{-1}).
 \end{split}}                                                       \tag{5}
$$
确实第一行左侧由 (1) 就是 $\log[M(b)/M(a)]/\ell$，边项精确为 $\log[Y(b)/Y(a)]/\ell$。第二行代入 $Z$。由 $m\asymp g_X$ 及滑动幂 $1/2<\alpha\le\beta<1$，第一行左侧在任意充分长的对数区间一致落在 $(0,1/2)$ 的同一紧子区间。因而正三点的加权和必须长期超过二点的平移项，单凭 $U>0$ 看不出这个严格差额。

对伸缩不变概率，(5) 的误差消去，$\bar d$ 换为 $E D(1)$。特别若要在该概率下让体迹矩归一值 $Z$ 有零均值，三点宽度比的均值就须精确为 $3-E D(1)$。还有一条不取对数的平衡，由
$\partial Y=U/m-2D-(1-D)Y$ 和 $Y=D-\mathcal V/(tm)$，
$$
   E\!\left[\frac{U}{m}\right]
       =(E D)(3-E D)-\operatorname{Var}(D)
                   -E\!\left[(1-D)\frac{\mathcal V}{tm}\right] ,
                                                                    \tag{6}
$$
各项均在单位高度取值。未声称局部 $D$ 逐点小于一。即使右端的带权迹均值为零，只要有效磁化指数有波动，平均三点量便严格低于用平均指数代入固定端的值。这里真正剩下的是两份有号比较，(3) 的严格下盖没有把 $tU/M$ 钉到 (5) 的阈值，也没把 (6) 的方差与体迹项排成同号。故这组单壁诊断尚不排除非固定动力学。


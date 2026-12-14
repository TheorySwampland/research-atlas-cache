# 原格的微小二体变化，逐边小于精度跳率仍可留下有限反射响应

## 1　所有长度在同一份临界格上

用[原格磁精度 (1)、(4)](directtail.md)、[任意间距的磁对 (2)](hotpair.md)及其所用的 t17z 固定定标 (2)、[逐尺度剪切 (3)](elastic.md)、[层距 (4)、(7)](spacing.md)及各自候选输入。记
$$
 G(z)=\langle\sigma_0\sigma_z\rangle,\quad
 V(l)=l^3G(l e_1),\quad Q=\mathcal F^{-1}(1/\widehat G),\quad
                          J_*(z)=-Q(z)\quad(z\ne0).
$$
其中 $V$ 的滑动指数位于 $1<b_-\le b_+<2$，大距离 $J_*(z)\asymp |z|^{-3}/V(|z|)>0$。$J_*$ 为协方差的精度跳率，并非原 Hamiltonian 的最近邻耦合。下述扰动均在**未改动的临界最近邻真空**求零剂量系数，长边允许有号。全篇为纸面候选。

取 $0\not\equiv v\ge0$ 光滑紧支于 $(2,3)$，高度参数 $R$ 为大整数。设
$$
    \mathcal M_R=\{m=2^j:R^{1/4}\le m\le R^{3/4}\},
                          \qquad N_R=|\mathcal M_R|\asymp\log R .
$$
在每个中心 $x=(z,n)$ 和半距 $m$，将轴向端点 $\pm m e_i$ 涂开为小角锥。具体取 $\mathcal C_{i,m}=\{l\in\mathbb Z^3:|l-me_i|\le\delta m\}$，$\delta$ 为充分小的固定正常数，令
$$
 \begin{split}
     P_{i,m}(x)&=\frac1{|\mathcal C_{i,m}|}
                      \sum_{l\in\mathcal C_{i,m}}\sigma_{x-l}\sigma_{x+l},\\
     D_m^\delta&=P_{3,m}-(P_{1,m}+P_{2,m})/2,\\
     A_R(z)&=\frac1{N_R}\sum_{m\in\mathcal M_R}
                \sum_n v(n/R)\frac{D_m^\delta(z,n)}{m^3 G(2m e_1)} .
 \end{split}                                                       \tag{1}
$$
所有系数已定，不用按尺度求解消热方程。写 $\theta$ 为第三坐标反射。定义正半空间作用的反射响应
$$
        \mathcal E_R=R^2\sum_{z\in\mathbb Z^2}
                         \langle A_R(0)\,\theta A_R(z)\rangle .
                                                                    \tag{2}
$$
等价地，对横向边长 $L$ 的方片将 $A_R$ 相加，在反射内积中取模平方，乘 $(R/L)^2$ 再送 $L\to\infty$。横向绝对可和见第 3 节，故 $\mathcal E_R\ge0$。

**结论。** $\mathcal E_R=O(1)$。沿给出任一实际切线 $X$ 的原格尺度列，
$$
 \boxed{\quad
 \begin{array}{ll}
       X\ \text{固定}&\Longrightarrow\ \mathcal E_R\longrightarrow0,\\
       X\ \text{非固定}&\Longrightarrow\ \liminf\mathcal E_R>0 .
 \end{array}\quad}                                                  \tag{3}
$$
由[固定端选择](selection.md)的同一候选条件，C 等价于 $\mathcal E_R\to0$。这是一次原格尺度极限，壳数与每个间距均同时发散。

另一方面，把任意横向方片内的 $A_R(z)$ 相加，用 $\sigma_a\sigma_b=1-(\sigma_a-\sigma_b)^2/2$ 精确写成二次型 $K_R$，即 $\sum_{a,b} K_R(a,b)\sigma_a\sigma_b$。常数按三轴消掉。可直接取全横向的二次型核。它具有零行和。以下估计对任意片宽成立，甚至允许在 (1) 的每个 $m,z,n$ 处另乘任意模至多一的实系数，三轴共用，
$$
 \boxed{\begin{aligned}
     |K_R(a,b)|&\le \frac C{N_R} J_*(a-b)
                  &&\text{在全部被改动的非对角边上},\\
    \sup_a\sum_b|K_R(a,b)|
                 &\le\frac C{N_R V(R^{1/4})},\\
     |\langle f,K_R f\rangle|
                 &\le\frac C{N_R}\langle f,Q f\rangle
                   &&(f\ \text{有限支撑}).
 \end{aligned}}                                                     \tag{4}
$$
特别在真实真空方差单位下 $\|G^{1/2}K_R G^{1/2}\|\lesssim1/\log R$，单站条件场的最大改变量还多一份幂小。若只保留磁四点的两种跨镜 Wick 配对，(2) 为 $O(R^{-\eta})$，某个 $\eta>0$。因此这里的零动量反射响应对高斯二体能量的比较若能在这组**具体的无迹角锥差**上做到趋零，就会排除一切非固定切线。

## 2　把轴向剪切铺开并保持同一符号

写 $D$ 为最近邻三轴剪切，记 $Q_l^x$ 为到 $x$ 处半宽 $l$ 立方外的条件预测。存在实数 $a_m^\delta$，在 $l\ge C_0 m$ 时
$$
    \left\|Q_l^x\left[
       D_m^\delta(x)/G(2m e_1)-a_m^\delta D(x)\right]\right\|_\infty
                        \le C(m/l)^{3+\gamma}.                     \tag{5}
$$
而且对全部充分大 $m$，$a_m^\delta$ 同号，$|a_m^\delta|\asymp m^3$。

确实先用[近对第 2 节](hotpair.md)的轴向结论，记轴向系数为 $a_m$。两端在相距 $2m$ 的固定比例互离小球作外预测，按[磁差分 (1)][diff]各端一步变化的上界为 $C\sqrt{G(me_1)}/m$，零阶为 $C\sqrt{G(me_1)}$。故涂开后的归一读数与轴向读数在半径 $4m$ 外预测的差至多 $C\delta$，相邻整数 $m,m+1$ 的轴向归一读数之差则至多 $C/m$，分母变化也用同一差分。两份差仍在同一无迹表示中，逐轴差可先取第一轴减第二轴，关于坐标翻转偶、两轴交换奇。由[升温稿](hot.md)所用的 t17z 固定定标 (2)，该半径上的有界壁读数在此表示中向外传递，前项系数至多是 $C m^3$ 乘给定上确界，误差至多是 $C(m/l)^{3+\gamma}$ 乘该上确界。先到外半径的一个小固定比例用二次范数版，再由赔率换上确界，与近对稿证明相同。标尺唯一，因为 $\|Q_l^x D(x)\|_2\asymp l^{-3}$，送 $l\to\infty$ 即可。故
$$
             |a_m^\delta-a_m|\le C\delta m^3,\qquad
                         |a_{m+1}-a_m|\le C m^2 .
$$
由 $|a_m|\gtrsim m^3$，后式排除充分大整数间变号，前式在固定充分小 $\delta$ 下保号并给下盖。这同时证明 (5)。也可仅由轴向误差在 $l=B m$ 和邻档差分得
$|a_{m+1}-a_m|/m^3\lesssim B^3/m+B^{-\gamma}$，同样足以定号。

## 3　真实反射响应与两份 Wick 配对

写 $d_m=a_m^\delta/m^3$，$\bar d_R=N_R^{-1}\sum_m d_m$，则 $|\bar d_R|\asymp1$。在两中心相距 $L\gtrsim R$ 的配对中，把两端分别投到互离、半宽 $c L$ 的大盒外。按 (5) 每枚 $D_m^\delta/(m^3G(2m e_1))$ 预测等于 $d_m D$ 的预测加 $O(L^{-3}(m/L)^\gamma)$，$D$ 的预测为 $O(L^{-3})$。设
$$
              S(k)=\sum_{z\in\mathbb Z^2}
                     \langle D(0,0)D(z,k)\rangle .
$$
两高度在镜像侧，$L\asymp R+|z|$，故求和给
$$
      \mathcal E_R
        =\bar d_R^2 R^2\sum_{n,n'} v(n/R)v(n'/R) S(n+n')
                                               +O(R^{-\gamma/4}).
                                                                    \tag{6}
$$
这里 $R^2\sum_{n,n'}\sum_z L^{-6}=O(1)$，高度只沿所选支撑。由[层距 (7)](spacing.md)，沿实现 $X$ 的列，去掉 $\bar d_R^2$ 后主和趋于
$$
     \frac{\pi l_D^2}{2}\iint v(t)v(s)
                   \int_{t+s}^\infty r b_X(r)\,dr\,dt\,ds .
$$
$l_D\ne0$ 为原格固定剪切单位。固定时为零，非固定时严格正，得 (3)。

若保留不同 $m$ 的读数分开作横向反射 Gram，**先不除 $N_R$**，则同一计算给矩阵
$$
       c_R (d_m d_{m'})_{m,m'} + O_{\mathrm{op}}(N_R R^{-\gamma/4}),
          \qquad
       c_R=R^2\sum_{n,n'}v(n/R)v(n'/R)S(n+n').
$$
余项迹范数也趋零，因为再乘 $N_R$ 仍趋零。因此非固定列上只有一列本征值按 $N_R$ 增长，其余总和趋零。未把固定列上 $c_R=o(1)$ 误推成 $N_R c_R=o(1)$。

两类跨镜 Wick 配对的和是两条远磁二点的乘积，作为每个近端位移都是偶的。归一前在两端作三轴差，零阶消失，各用一次二阶 Taylor 余项。按磁差分，联合上界为 $C G(Le_1)^2(m/L)^2(m'/L)^2$，固定方向的离散 Taylor 可沿坐标逐步作差。除以两端标尺后至多
$$
               C L^{-6}(m/L)^{2\alpha-1}(m'/L)^{2\alpha-1} .
$$
这里 $2\alpha-1>0$，$m,m'\le R^{3/4}$，与 (6) 同法求和得严格幂小。组内 Wick 配对因轴对称为零。

## 4　逐边和真空相对上界

每个被改动的边有唯一中点，位移长度 $\asymp m$，只有有界多个 $m$ 可用。每个角锥含 $\asymp_\delta m^3$ 个格向量。因此各非对角边绝对值至多
$$
         C_\delta/(N_R m^3 V(m)) .
$$
按[原格精度 (1)](directtail.md)即 (4) 首式。固定一端，每档总和至多 $C/(N_R V(m))$，按滑动求和得第二式，含对角补偿。由差平方形式，任意系数和任意片上都受以下平移不变形式控制，
$$
         \frac C{N_R}\sum_z\sum_{|w|\ge1}
               \frac{|f(z+w)-f(z)|^2}{|w|^3 V(|w|)} .
$$
其去掉常数与 $1/N_R$ 后的 Fourier 乘子至多
$$
          C \sum_{k\ge0}\frac{\min(1,2^{2k}|p|^2)}{V(2^k)}
                                 \le C/V(1/|p|) .
$$
低端用 $b_+<2$，高端用 $b_->0$，$V$ 对小于一的参数按精度稿延拓。$1/V(1/|p|)\asymp 1/\widehat G(p)$，得 (4)。用的是被改动的远距离边上的正精度跳率，未假设全部短边符号。相对范数陈述也可先在 Fourier 离零紧支上按二次型作，再延拓到全空间。

由此，取随 $R$ 趋零且比精度跳率还小一个对数的长边变化，就能在非固定切线上维持有限的非零反射响应。已证明的有界性作用于真空两点以及单站条件场。它仍不能控制由连通四点承载的反射平方。

[diff]: ../../20261213-single-source-dynamics/work/difference.md

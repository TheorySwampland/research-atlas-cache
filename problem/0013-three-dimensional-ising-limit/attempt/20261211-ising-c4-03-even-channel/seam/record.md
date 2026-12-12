# 记录导数的完整二次上盖

ising-03，Lacia。使用[正扩张](extension.md)、[位置定位](position.md)、[梯度正则 (1)–(5)](../regular.md)、[小片质量 (1)](../mass.md)及各自同题条件。近对角用的是此前已有的一次积分上盖。以下给出新的二次结论，不假定相对梯度已在 07 端的指定联合闭型域。

记号同正扩张稿，$X=u_F\in\mathcal P$，$b_X=D X$，$h=u_H$，$D h=1$。$c_X(y,z)$ 是给定面后三点截断的归一比。沿用 07 端[带记录方程 (1)](../../20261211-ising-c4-07-radial-comparison/shell/mark.md)的分离形式
\[
        d_z b_X(y)=c_X(y,z)-b_X(y)c_H(y,z) \qquad(y\ne z).
\]

## 主张

取正扩张稿中未松弛的有限能量 $\mathcal E^\circ$，令 $e=(\xi,y),e'=(\xi',y')$，$\Delta v=v(e')-v(e)$。那么
\[
 \boxed{\quad
 E\iint |d_z b_X(y)|^2 M(dy)M(dz)
 \ \le\ \lim_{\ell\downarrow0}\lim_*
       \frac1{2t}\int_{|y-y'|\le\ell}|\Delta b_X|^2\,dq_t
 \ \le\ \|A X\|_2^2+\|V\|_\infty\|D X\|^2 .
 \quad}
 \tag{1}
\]
这里连续面记录的 $z$ 是原面梯度的变量，和标记在另一时刻的位置 $y'$ 不同。另有[信息不等式 (3)](information.md)的空间跳能。因此联合闭型所列的两项积分现在分别均为有限数。是否属于指定测试代数的能量闭包仍需另证。

## 先把导数放到记录上

以下 $Y\in\mathcal P$，$a(\xi,y)=f(y)\rho(\xi)$，$f$ 紧支 Lipschitz，$\rho$ 是有限个预测的有界光滑函数。证明
\[
 \lim_* \frac1{2t}\int a(e)\,\Delta Y\,\Delta b_X\,dq_t
     = E\iint a(\xi,y) b_Y(z)d_z b_X(y)\,M(dy)M(dz).
 \tag{2}
\]

首先，若 $w$ 为有界有限域元素，则
\[
             |\mathcal E^\circ(Y,w)|\le C_Y\|w\|_{L^4(\mu)} .
 \tag{3}
\]
用 $Y=D(Yh)-h b_Y$。[正扩张 (5)](extension.md)及该稿末节给 $Yh,h^2,Y\in\operatorname{Dom}A^{3/2}$。因此对 $g=D(Yh),h,b_Y$，
$|\mathcal E^\circ(g,w)|\le C\|w\|_2$，由 $h=D(h^2/2)$ 及正扩张 (2) 的原有限域式。对乘积用恒等式
\[
 \mathcal E^\circ(h b_Y,w)
   =\mathcal E^\circ(b_Y,h w)+\mathcal E^\circ(h,b_Y w)
         -\lim_*\frac1{2t}\int(w(e)+w(e'))\Delta h\,\Delta b_Y\,dq_t.
\]
末项按 Cauchy 用 $\mathcal E^\circ(b_Y,b_Y)$ 和
$\int |w|^2 G_t^h\,d\mu$，其中 $G_t^h$ 有一致 $L^2(\mu)$ 上盖，见正扩张 (4) 的证明。这就给 (3)。

对 $a b_X$ 作乘积差，由[位置定位 (5)](position.md)和[正扩张 (4)](extension.md)可得
\[
 \lim_* \frac1{2t}\int a(e)\Delta Y\Delta b_X\,dq_t
     =\mathcal E^\circ(Y,a b_X)
        -\int f(y)b_X(y)\Gamma(Y,\rho)\,d\mu.
 \tag{4}
\]
此处 $\Delta(a b_X)=a(e)\Delta b_X+b_X(e')\Delta a$，在第二项交换 $e,e'$ 后用
$\Delta a=f(y)\Delta\rho+\rho(\xi')\Delta f$。后一部分消失，前一部分用记录二次式，故没有隐含三因素的极限交换。

右侧对 $b_X$ 的值连续，只需 $L^4(\mu)$ 逼近。取固定小正尺度 $s$，令
\[
    b_{X,s}(x)=\frac{\Gamma_\xi(A_s^x,F)}{\Gamma_\xi(A_s^x,H)} .
\]
先以位置网格的各中心 $x_i$ 在 $f$ 支撑上用紧支 Lipschitz 单位分割 $\phi_i(y)$，取
$\sum_i \phi_i(y)b_{X,s}(x_i)$ 代入。每个 $b_{X,s}(x_i)$ 是有限预测的有界光滑函数，分母对固定 $s$ 在该紧集有确定正下界，可在实际值域之外截断。故用正扩张 (4) 和位置定位 (5)，(4) 右侧对该代入值恰等于
\[
      E\iint a(\xi,y)b_Y(z)
                   \sum_i\phi_i(y)D_z b_{X,s}(x_i)\,M(dy)M(dz).
\]
先固定 $s$ 送网格到零，值及导数在紧集的位置参数连续，有仅依赖 $s$ 和固定测试的确定上盖。导数的全局上盖可用[梯度正则 (2)–(4)](../regular.md)和商法则。然后送 $s\to0$。值在位置紧集一致收敛，分离位置的导数一致趋于 $d_z b_X(y)$。检查近对角，令 $r=|z-y|\vee s$，则
\[
       |D_z b_{X,s}(y)|\lesssim 1/B_r(z)
\]
于小距离，$B_r$ 如[位置定位 (2)](position.md)。这是同一商法则，上下参考的正振幅在固定倍率内可比。在尺度 $r$ 一圈或最内 $O(s)$ 内，对 $M(dy)M(dz)$ 取期望，绝对一次积分至多 $C r^{p-1}$。可直接取[梯度正则 (5)](../regular.md)中 $q=2,n=1$，在位置紧集以 $N_2$ 代上盖，用固定半径传递到 $M$。各圈可和。$z$ 远离 $y$ 的部分有统一常数上盖，因 $y$ 有界，见同稿 (4)。$M(P)$ 二次可积。故可传极限，得到 (2)。

## 分离位置的检测

对 $\pi$ 几乎每张面，若实函数 $w\in L^1(M)$ 满足
\[
                \int w(z) G_s^x(z)\,M(dz)=0
 \quad \text{对所有有理 }x\text{ 和所有充分小的二幂 }s,
 \tag{5}
\]
则 $w=0$ 于 $M$ 几乎处处。$G_s^x=b_{A_s^x}$。可先按位置紧集选统一的门槛。对固定 $s$，$G_s^x$ 有位置 $x$ 的连续版本且 $x$ 在紧集时有全局上盖，由正高度光滑窗平移及[全局比较](../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)。故 (5) 自动扩到所有实 $x$。

用半径 $r$ 圆盘 $D_r(x)$，令
\[
      L_r(x)=\frac{r M(D_r(x))}{B_r(x)^2}.
\]
在每个紧片 $K$ 和充分小的 $r$ 上有
\[
         E\int_K [L_r+1/L_r]\,M(dx)\le C_K .
 \tag{6}
\]
确实以直径 $r/8$ 的格片覆盖。对每格中心 $x_0$，$B_r(x)$ 与 $B_r(x_0)$ 双向可比，且 $B_r(x_0)$ 又可换成只读 $C r$ 之外的振幅，固定 $C$ 大，按[点标记 (5)](../mark.md)及固定倍率 Harnack。将 $D_r(x)$ 及当前格片的质量上盖为 $M(D_{2r}(x_0))$，下盖用 $D_{r/2}(x_0)$。用[小片质量 (1)](../mass.md)的外部条件正负矩以及 $E B_r(x_0)^2\lesssim r^3$，每格在 (6) 至多 $C r^2$。圆与方片按内外固定倍夹住。这给 (6)。

取二幂半径 $s_n\downarrow0$，$s_0$ 足够小。由 (6) 和 Fatou，对 $E M$ 几乎所有 $(\xi,x)$，
\[
 \liminf_{n\to\infty}\left[
       \frac1{L_{s_n}(x)}
          +\sum_{j=0}^n\frac{s_n}{s_j} L_{s_j}(x)\right]<\infty .
\]
对这些点选一条有界子列。以
\[
                P_{s,x}(z)=\frac{s G_s^x(z)}{B_s(x)}
\]
作正测试。其质量在 $D_s(x)$ 上至少为 $c L_s(x)$，在半径 $s_j$ 的一档内至多为 $C(s/s_j)L_{s_j}(x)$，由[位置定位 (2)](position.md)。距 $x$ 大于任一固定 $\delta>0$ 时点值至多 $C_\delta s$。对这张面上的 $w$，取相对有限 Borel 测度 $M$ 的球微分点 $x$，即半径趋零时球内 $|w-w(x)|$ 的 $M$ 平均趋零。由欧氏空间的测度微分定理，几乎所有 $x$ 如此。于是 $P_{s,x}$ 乘 $|w-w(x)|$ 的积分沿所选子列趋零。给定小 $\epsilon$，足够小档的误差至多是上面有界和乘 $C\epsilon$，余下部分用点值上盖。因为测试总质量有正下界，(5) 迫使 $w(x)=0$。这说明检测结论对同一张典型面上的每个 $w$ 成立，子列可以依点而变。

## 对偶与近对角

令 $a_i=f_i(y)\rho_i(\xi)$ 如 (2)，$Y_i\in\mathcal P$。在 (2) 先对有限项求和。左侧仅需保留 $|y-y'|\le\ell$，因为其余部分有一端落在固定紧集且两位置相隔，$q_t$ 质量 $O_\ell(t)$。由记录四次式与 Cauchy，远对上 $\Delta Y_i$ 的二次积分除以 $t$ 趋零。再次用 Cauchy 与[正扩张 (4)](extension.md)，有
\[
 \left|E\iint d_z b_X(y)\sum_i a_i b_{Y_i}(z)\,M(dy)M(dz)\right|^2
    \le C_X\ E\iint \left|\sum_i a_i b_{Y_i}(z)\right|^2\,M(dy)M(dz),
\]
其中 $C_X$ 可取 (1) 的中项。故存在 $v\in L^2(\pi M M)$ 表示左边的线性泛函，$\|v\|_2^2\le C_X$。被表示的原函数局部在 $y$、全体 $z$ 上为一次可积，见 (2) 的证明。因此取可数个 $Y_i=A_s^x$，并对乘子 $f_i,\rho_i$ 作单调类延伸，得对 $\pi M$ 几乎所有 $(\xi,y)$，$z\mapsto v(\xi,y,z)-d_z b_X(y)$ 满足 (5)。所用预测代数生成面记录，因其含任意面柱函数的任意正时间预测，时间趋零后可在二次空间逼近，且 $\pi M$ 的面边际对 $\pi$ 绝对连续。由检测结论即得 $v=d_z b_X(y)$。这证明 (1)。

同一论证适用于若干 $b_X$ 的有限线性组合。其余可能的连续能量若存在，则与所有记录方向正交。本页没有将这种正交方向设为零。

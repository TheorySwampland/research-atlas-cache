# 同一条坐标轴上的两个近邻反射平方之间的正核

Lacia，`ising-trace`。题定三维临界零场无限自由态。采用[原格径向守恒 (2)–(4)](sum.md)、[固定面函数 (1)–(4)](primitive.md)与[三射线的差分精度](ray.md)及其候选上游。以下消掉混合分量，只留**同一条轴**上的两个非负反射平方。得到逐尺度严格正余量、正核比较与有限档判据。没有证明相反方向。

## 两个平方

取 $P_i(z)=\sigma_z(\sigma_{z+e_i}+\sigma_{z-e_i})/2$，
$$
 \begin{aligned}
       D&=P_3-(P_1+P_2)/2,\qquad J=P_1-P_2,\\
       U(n)&=\tfrac23 E[D(0)D(ne_3)],\qquad
       V(n)=\tfrac12 E[J(0)J(ne_3)] .
 \end{aligned}                                                       \tag{1}
$$
两个常因子只为使方向矩阵的模为一。两个核移去固定初段后均是正转移的矩，所以有非负 Laplace 延拓，在大正实轴上仍写 $U,V$。可直接把整层读数向测量端外移固定格数再条件到平面，反射配对恰给原距离。取[固定面函数](primitive.md)的 $f(n)=C_{\rm tr}(n,0)$ 及同样的谱延拓。置 $a=\sqrt3$，定义
$$
 \begin{aligned}
   w(s)&=2a e^{-3s}\sinh(as),\\
   p(s)&=e^{-3s}\left[2\cosh(as)+a\sinh(as)-1\right],\qquad s\ge0 .
 \end{aligned}
$$
$w$ 是概率密度，$p$ 正且积分为 $7/6$。定义
$$
       \mathcal R(r)=r^6 U(r)-
             \int_0^\infty w(s)(re^s)^6 V(re^s)\,ds .
$$
对某个 $\epsilon>0$，随 $r\to\infty$，
$$
 \boxed{\qquad
     \mathcal R(r)=l_D^2\left[
         \tfrac16 r^6 f(r)+\int_0^\infty p(s)(re^s)^6 f(re^s)\,ds
                      \right]+O(r^{-\epsilon}) .
       \qquad}                                                       \tag{2}
$$
所有右边主项非负。左边可把距离全改为向下取整，权中六次幂亦可一同取整，误差 $O(r^{-1})$。在实际切线上，$U,V,f$ 换成 $q_0,q_2,b_X$，$l_D=1$，则 (2) 是任一 $r>0$ 的精确等式，余量在每一非固定切线上处处严格正。此时
$$
           r^{-6}\mathcal R(r)
$$
完全单调。等价地，$q_0$ 的轴向 Laplace 测度中含有一份确定的 $q_2$ 测度的正平均，剩余测度恰为 $b_X$ 的确定正平均。这是连续核的测度等式，未将格上带小误差的点态等式倒推出原格谱序。

## 只在相邻三个距离读数

对整数 $n$ 置
$$
 \begin{aligned}
        \delta U(n)&=(U(n+1)-U(n-1))/2,\\
        \delta^2_* U(n)&=U(n+1)-2U(n)+U(n-1),\\
        Z(n)&= n^2\delta_*^2 U(n)+7n\,\delta U(n)+6U(n)-6 V(n).
 \end{aligned}                                                        \tag{3}
$$
有同一型的逐点定量正余量
$$
 \boxed{\begin{aligned}
     \frac{Z(n)}{l_D^2}
        &= f(n)+3\int_1^\infty t^2 f(nt)\,dt+
                         \tfrac16 (r\partial_r)^2 f\big|_{r=n}
                             +O(n^{-6-\epsilon}),\\
     Z(n)&\ge l_D^2\left[\tfrac{23}{24}f(n)
                       +3\int_1^\infty t^2 f(nt)\,dt\right]
                                -C n^{-6-\epsilon}.
 \end{aligned}}                                                      \tag{4}
$$
$|Z(n)|\le C n^{-6}$。因此
$$
 \boxed{\qquad
   \limsup_n n^6 Z(n)\le0\quad\Longleftrightarrow\quad
   n^6 f(n)\to0\quad\Longleftrightarrow\quad
   \limsup_n\mathcal R(n)\le0 .
      \qquad}                                                        \tag{5}
$$
三者也等价于 $n^6 Z(n)\to0$ 或 $\mathcal R(n)\to0$，由[全方向原格核 (3)–(4)](primitive.md)等价于应力迹的全距离小量。加 07 的选择等候选后等价于完整 C，见[横面稿 (2) 后](area.md)。若只在二幂距离有 $Z(2^j)\le0$ 最终成立，由 (4) 中的余幂和[横面稿 (1)–(2)](area.md)已经足够纯幂及 Atlas #13。没有从两个原始核的反射正性推出这个上盖。

## 二阶消去

先在连续切线上写 $E=r\partial_r$，用[轴向守恒 (3)](axis.md)得
$$
       (E+3)g=E b_X/6,\qquad
       (E+3)q_0=3q_1+E g,\qquad
       (E+3)q_1=q_0+2q_2+2g .
$$
消去 $q_1$，
$$
 \boxed{\qquad
       [(E+3)^2-3]q_0-6q_2=6g+E^2 b_X/6 .
       \qquad}                                                       \tag{6}
$$
$6g=b_X(r)+3\int_1^\infty t^2 b_X(rt)\,dt$。对正谱核的每个指数 $e^{-mr}$，$E^2$ 的乘子是 $(mr)^2-mr\ge-1/4$，故得 (4) 的常数。若用连续的三维质量表示 $b_X=\int e^{-mr}d\rho(m)/r$，则 $E^2$ 的乘子为 $1+mr+(mr)^2$，还可加强。上面原格版不需要这个加强。

原格上，$U/l_D^2,V/l_D^2$ 正是 $q_0,q_2$ 到 $O(r^{-6-\epsilon})$。见[三投影](ray.md)和 $D$ 对应的轴对称矩阵 $\operatorname{diag}(-1/2,-1/2,1)$。按[原格径向稿 (2)–(4)](sum.md)将上面的三个一阶方程改为 $O(r^{-6-\epsilon})$ 误差，$b_X$ 换成 $f$。所需的一阶方程误差在再作一次 $E$ 后仍有余幂。具体在 $r$ 的固定倍率档，以 $r$ 作单位及六次方乘法，格点核的每个固定阶差分均有上盖，采用固定四阶以上的局部插值及光滑分割。因而各一阶方程余量的二阶导数有一致上盖，内插即得一阶余幂。$U,V,f$ 的谱延拓亦有相同固定阶上盖，因 $|f^{(j)}(r)|\le C_j r^{-j} f(r/2)$，另两者同理。故整点比较可补成连续比较并内插到二阶，精度中各次正幂依次缩小即可。再由[三射线 (5) 后](ray.md)的 $g$ 公式和 $E^2+6E+6=r^2\partial_r^2+7r\partial_r+6$ 得 (4)。导数改为 (3) 仅付 $O(n^{-7})$。若 $n^6 f(n)\to0$，支配收敛和半距导数界也给上界趋零。

## 反解时两个核都为正

设 $z=-E$，对任一 $c<6$，$(z-c)^{-1}$ 作用在 $O(r^{-6})$ 核上为
$$
               F\longmapsto\int_0^\infty e^{cs} F(re^s)\,ds .
$$
在有一阶上盖时对原函数作分部即可双边消去，右端无边界常数。在 $O(r^{-6-\epsilon})$ 余项上仍给同样余幂。由 (6) 和 $(z-3)g=z b_X/6$，从 $q_2,b_X$ 到 $q_0$ 的两项分别是
$$
       \frac6{(z-3)^2-3},\qquad
       \frac{z(z^2-3z+6)}{6(z-3)((z-3)^2-3)} .
$$
第二项分解为
$$
        \frac16-\frac1{z-3}
          +\frac{1+a/2}{z-3-a}+\frac{1-a/2}{z-3+a}.
$$
两个根 $3\pm a$ 都小于六。展开原函数并移入六次权后给 (2)，各质量可直接取 $z=6$ 核对。在连续情形，去掉六次权后每项都是正的指数平均，Tonelli 与 Laplace 唯一性即给测度结论。在原格上，非负主项误差可统一除去一个 $O(r^{-\epsilon})$，仍没有得到其余量消失。

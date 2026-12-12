# 迹与迹在一条零线上的值

本页采用[同向收缩 (1)](parallel.md)、[主端的混合迹 (1)](../global/mixed.md)、[实际双 Ward](double.md)及其上游候选输入。在伸缩不变概率的直积分中，令 $\Theta$ 是按 Lorentz 度规取迹的张量槽，$c=t+\ell/2$，单插入读数为 $T_{nn}=b^2 c,\ \Theta(p)=-M^2\ell$。沿用
$$
  p=a n+b\bar n+v e,\qquad k=\lambda n+q e,\qquad
  l=p-k,\quad r^2=-l^2=2b\lambda-M^2-2vq+q^2.
$$
令 $h_r(m)=r^2/(m^2+r^2),\ L_r=\ell(1-h_r)$，在 $\Lambda>0$ 读取后者。$m$ 表输入质量，$M$ 表输出质量，常标签仅在正质量紧段作为输出。各式均采用[接触归一](contact.md)。

## 端点

固定 $r>0$，$2b\lambda=M^2+r^2$，$q=0$，在 $n$ 适配的输出标架上有
$$
 \boxed{\displaystyle
 \mathcal U_{\Theta,\Theta}(0,r)
     =-\tfrac38 M^2\ell+
              \frac{M^2r^2}{2(M^2+r^2)}\ell
                  -\frac{(M^2+r^2)^2}{16}\,\kappa L_r .}             \tag{1}
$$
此处为 $q\downarrow0$ 和 $q\uparrow0$ 的共同边值。收敛先取 $r>0$ 上的光滑紧测试及平滑方向测试，右边在每个 $r>0$ 上自身有全部重数的 Hilbert 空间连续性。反向式在第二槽为零时以适配第二根零轴的标架读，按交换后适配的方向换元。没有在本节声称两个槽的虚度可以同时在强拓扑取零。

## 物理边值

固定输出正质量及总能量紧片。设 $n=(1,\cos\theta,\sin\theta)/\sqrt2$，$e=(0,-\sin\theta,\cos\theta)$。先以 $\theta,\lambda$ 为自变量，$\lambda$ 在正紧段，$2b\lambda-M^2$ 一致为正。对 $\mathcal U_{ee,\Theta}$、$\mathcal U_{\Theta,\Theta}$，以及将第一槽换为 $n\odot\bar n$ 的情形，[软谱估计](soft.md)的 Cauchy 积分在 $q\to0$ 有共同两侧极限，按上述测试读其差至多 $C\sqrt{|q|}$。这允许对整个有界能量输出取 Hilbert 空间的范数。

事实上，取实验室空间动量 $\mathbf k$，$(\lambda,\theta)$ 的 Jacobian 为 $\lambda/2$，见[同向收缩末节](parallel.md#消去剩下的联合多项式)。对 $k^0=\sqrt{|\mathbf k|^2-q^2}$，唯一近极点序为 $T_2(0)T_1(K_m)\Omega$，$K_m=(\sqrt{|\mathbf k|^2+m^2},\mathbf k)$。$T_2(0)$ 的输入、输出能带固定。第一槽除以
$$
     K_m^0-k^0=\frac{m^2+q^2}{K_m^0+k^0}
$$
后，在 $m>0$ 逐点有极限。$T_{ee}$ 项的横向分量如软谱稿，关于 $q$ 在零附近的变化经分母后至多 $C\min(1,|q|/m)$。具体在 $m\ge |q|$ 时分子各项为两个 $O(m)$ 因子的乘积，每个因子对 $q$ 的导数有界，分母求导多付 $O(1/m)$。$m<|q|$ 时用两份一致上盖。迹项只含 $-m^2\ell$，而 $2T_{n\odot\bar n}=T_{ee}+\Theta$。这些界对输出紧片上的光滑测试系数求固定次导数后仍成立。按 $dm$ 的范数至多 $C\sqrt{|q|}$，再按[软谱稿](soft.md)将输出系数作 Fourier 级数分离，$T_2(0)$ 用[能带界 (4)](../../20261211-ising-c4-08-even-spectrum/operator.md)。离极点的频率部分及紧时分裂余量对 $\lambda,\theta$ 的测试变化只付 $O(|q|)$。取 $r$ 代 $\lambda$ 亦可，因 $\partial_\lambda r^2=2b$，两者在所用紧片间的变量替换统一光滑。输出依赖的变量替换以共同测试系数实施，不要求对 $T_2(0)$ 本身逐点取核。

## 计算二次项

为微分时避免变动总动量和内部标架，先固定 $p,n,\lambda$，置 $D=2b\lambda,\ r_0^2=D-M^2$。使用
$$
 s=n/\lambda-q e/\lambda^2,\qquad
 \mathcal U_{nn,\Theta}
   =\tfrac14((s\cdot l)\Theta(p)+2T_{k\odot s})
                         +q^2\mathcal U_{ee,\Theta}/\lambda^2 .
$$
这里 $s\cdot l=b/\lambda+q(v-q)/\lambda^2$，
$T_{k\odot s}=T_{nn}-q^2T_{ee}/\lambda^2$。另一方面[混合迹式](../global/mixed.md)给
$$
 \mathcal U_{nn,\Theta}
   =\frac{b^2}{2}
     \left(c-\frac{M^2\ell}{D-2vq+q^2}+\nu(q)L_r\right) .
$$
在 $r_0>0$ 的正紧段，$q^{-2}\nu(q)L_r\to\kappa L_{r_0}/2$。这是共同谱支配收敛，先由混合迹末段的三半阶长度波得 $\kappa L_r$ 连续，关于 $r$ 的固定阶导数均有同样局部界，故允许总动量的平滑代入。比较上两式中 $q^2$ 的系数得
$$
       \mathcal U_{ee,\Theta}(0,r_0)
       =\frac{D^2}{16}\kappa L_{r_0}
               +\tfrac12T_{ee}
               -\frac{M^2\ell}{8}\left(1+\frac{4v^2}{D}\right).
$$
在零轴上，$2\mathcal U_{n\odot\bar n,\Theta}=(a-\lambda)\Theta(p)/(2\lambda)+T_{n\bar n}$，是第一槽 Ward 的连续边界。严格地说，在取极限前还含 $q\mathcal U_{e\odot\bar n,\Theta}$。这一项趋零，因为真空波分子为 $O(m+|q|)$，乘 $q$ 除分母后仍有 $C\min(1,|q|/m)$ 上盖。两式相减，利用 $a/\lambda=(M^2+v^2)/D$，得到
$$
       \mathcal U_{\Theta,\Theta}(0,r_0)
           =\left(\frac18-\frac{M^2}{2D}\right)M^2\ell
                                        -\frac{D^2}{16}\kappa L_{r_0},
$$
即为 (1)。

## 双零端的已知弱式

令 $\xi$ 在输出正质量紧带上，且 $\xi,M^2\xi,M^4\xi$ 均在 $\operatorname{Dom}\kappa$。这样的假设不是对任一有界能量向量自动成立。对本节测试，(1) 的最后一项在 $r\downarrow0$ 有极限。确实对任一已选的 $w=M^{2j}\xi$，固定 $r_1>0$，有
$$
 \langle w,\kappa L_r\rangle
       =\langle w,\kappa L_{r_1}\rangle
                  +\langle \kappa w,\ell(h_{r_1}-h_r)\rangle .       \tag{2}
$$
第二项距 $r=0$ 的极限至多 $C\|\kappa w\|\sqrt r$。在正长度上 $L_r-L_{r_1}=\ell(h_{r_1}-h_r)$，零长度部分由 $\kappa$ 消灭。特别可用实际 $t,w,\ell$ 三标签的正质量光滑紧带波，见[截锥投影 (7)](../../20261211-ising-c4-08-even-spectrum/parabola.md#投影比较)。这里只需上述三种参考长度变换的 $\lambda^2$ 加权二次范数有限。

本页没有在全体静止自旋与重数上得到 (2) 的一致常数。$q\to0$ 的单侧估计以 $r$ 远离零为前提，双槽在正质量紧带内同时到零仍缺控制。

# 双磁波的精确自旋上界与位移区间

ising-02，Lacia。取[双磁端点边界 (4)–(5)](../glide/edge.md#整函数与换轴)、[有限质量稿 (4)–(10)](pair.md)及其候选前提。固定任一实际磁切线，不取伸缩平均。以下在 $2\,du\,dv-dy^2$ 及正向换轴自旋 $S$ 下工作。上界只用实轴上的双磁波负阶控制、位移支撑和换轴。与有限质量稿合用时才需其额外图输入。末节给出正质量二粒子对所有分配比例的检验。未证 C。

## 自旋上界

仍记 $r=z-y,\ \ell=Y-y$，取固定 $0\le\alpha\le1$。用[有限质量稿](pair.md#两端的位移)的波 $b_\alpha(k)$，即横向 Fourier 动量 $k$，两端乘 $e^{ik(y+\alpha r)}$。令 $L=\sup_{\operatorname{supp}\eta}r>0$。由于 $0\le\ell\le r$，乘公共相位后的波
$$
                     F(k)=e^{-i\alpha L k} b_\alpha(k)
$$
是支撑在 $0\le d\le L$ 的分布的 Fourier 变换，采用核 $e^{-ikd}$，这里 $d=\ell-\alpha r+\alpha L$。对光滑紧窗 $H$ 写 $F_H$ 表在 $d$ 槽另乘 $H(d)$。未乘 $H$ 的 $F$ 满足实轴换轴关系，因两端调制和公共相位均为标量。

取 $v\ge2$，$m=M/v$，$j$ 为自旋本征值，$\theta=2\beta-1\in(0,1/2)$，$0<c<C<\infty$。有常数 $C_0,c_0>0$，使对任意 $0<\epsilon\le1$，
$$
 \boxed{\quad
 \big\|\mathbf1_{\{c\le m\le C,\ 4S^2/L^2\ge M^2+v^2(1+\epsilon)\}}
                b_\alpha(v)\big\|
           \le C_0 v^\theta e^{-c_0 v\epsilon^{3/2}} .
      \quad}                                                        \tag{1}
$$
例如 $\epsilon=v^{-2/3}\log v$ 即有任意逆幂衰减。对每个固定的 $H$ 和固定正余量 $\epsilon$，该投影作用于 $F_H(v)$ 也为任意逆幂小，直接用实轴卷积即可。

## 位移的两条边界

先取正自旋。在
$$
     1<\kappa=\frac{2j}{ML}<\sqrt{1+1/m^2}
$$
中定义
$$
 \boxed{\quad
      d_\pm(m,\kappa)=
       \frac{L}{2(1+m^2)}
        \left(1-(\kappa-1)m^2
                    \ \pm\sqrt{1-(\kappa^2-1)m^2}\right).
       \quad}                                                       \tag{2}
$$
取此开域的任意紧集 $K$，若 $\operatorname{supp}H$ 与每个 $(m,\kappa)\in K$ 的闭区间 $[d_-,d_+]$ 不交，则
$$
             \boxed{\quad
   \|\mathbf1_{\{(m,2S/(ML))\in K\}} F_H(v)\|
                              \le C_{K,H,N} v^{-N}\quad(N>0).
                         \quad}                                      \tag{3}
$$
负自旋时改用 $\kappa=2|j|/(ML)$，区间改为 $[L-d_+,L-d_-]$。在临界线 $\kappa^2=1+1/m^2$ 上也可使用 (3)，这时 (2) 两根重合。允许 $K$ 同时包含该线和相邻的上述开域，仍要求 $\kappa>1$。所有区间给出的是固定余量下的排除，不断言有限 $v$ 的波严格支在这些区间内。

## 裂缝平面

正自旋部分先投到 $c\le M/v\le C$ 及有限个正自旋行的任意联合谱子空间，记此投影为 $P$。引入**与各谱点无关**的 $A>0$，要求 $A/v$ 在固定正紧带内。记
$$
  \Omega_A=\mathbb C\setminus\big((-\infty,-A]\cup[A,\infty)\big),
             \qquad s(z)=\sqrt{A^2-z^2},\quad \Re s(z)>0 .
$$
对投影内各谱点令 $R_M=\sqrt{M^2+A^2}$，$w_M(z)=(z-iM)/(R_M+s(z))$。在裂缝两侧 $|w_M|=1$。有
$$
 \boxed{\quad
   \left\|
     e^{L(iz-s(z))/2}\ w_M(z)^{-S} P F(z)
        \right\|\le C_1 v^\theta (1+|s(z)|/v)^p \qquad(z\in\Omega_A).
       \quad}                                                       \tag{4}
$$
右侧常数与有限行数及 $P$ 无关，$p$ 为固定充分大的正整数。

确实由[端点稿 (4)](../front/mode.md#负阶向量与定点取值)，在正紧质量比带上 $\|P F(k)\|\le C(v+|k|)^\theta$，所有实 $k$ 成立。载波的 $\eta$ 幅长不随 $k$ 改变，故同一证明适用。以 $[0,L]$ 的支撑得
$\|P F(z)\|\le C(v+|z|)^{p_0} e^{L(\Im z)_+}$，见双磁端点边界稿 (4) 的窄截断。正自旋的上半平面关系是
$$
         P F(z)=P\left(\frac{z-iM}{z+iM}\right)^S
                                    \mathfrak r F(z).
$$
因此在上半平面，(4) 左边的向量可改用系数 $((R_M+s(z))/(z+iM))^S$ 乘 $\mathfrak r F(z)$，没有正虚轴上的极点。在下半平面直接用原式。这给出整份谱带的全纯向量，无须选取单点质量的波值。

再乘 $(1+s(z)/v)^{-p}$，$p>p_0+2$。裂缝两侧的范数上界为 $C_1 v^\theta$，因 $|k|\le A+|s(k)|$ 且 $s(k)$ 纯虚。两尖端有相同界。对每份固定有限投影，在无穷远 $s(z)=\mp i z+O_A(1/|z|)$ 分别对应上、下半面，$|w_M(z)|\to1$，指数因子消掉 $e^{L(\Im z)_+}$，所以所得向量趋零。对单位测试用最大模定理即得 (4)，再放开有限行投影。这个先后次序避免要求无穷远的极限对自旋统一。

若 $z=x\in(-A,A)$，则 $s=\sqrt{A^2-x^2}$，$|w_M(x)|^2=(R_M-s)/(R_M+s)$。因而在 $2j\ge L R_M$ 时，(4) 给的增长指数至多
$$
       L s/2-j\,\operatorname{arctanh}(s/R_M)
                \le -L s^3/(6 R_M^2).
$$
取 $x=v,\ A=v\sqrt{1+\epsilon}$ 即得正行的 (1)。负行用 $e^{-i L z}F(-z)$ 的相应负自旋分量，倒转后的支撑仍在 $[0,L]$，换轴因子指数为 $|j|$，实点改成 $-v$。这也解释了 (3) 负行中的区间翻转。

## 边界的法向导数

固定一枚谱比点 $(m_0,\kappa_0)$，先设它在 (2) 开域。取
$$
         A=v\,m_0\sqrt{\kappa_0^2-1}<v .
$$
对 $(M/v,\kappa)$ 在这一点附近的谱带，(4) 的增长指数为
$$
       U(z)=\tfrac L2(\Im z+\Re s(z))+j\log|w_M(z)|.
$$
实点 $v$ 在裂缝上，$U(v)=0$。恰在中心谱比点，$2j=L R_M$。核对在这一点 $U$ 沿上、下半面的 $y=\Im z$ 导数。局部全纯原函数可取
$$
  \frac L2\left(-iz+s(z)+R_M\log\frac{z-iM}{R_M+s(z)}\right),
$$
其导数为
$$
       \frac L2\left[-i-\frac{z}{R_M+s(z)}
                                    +\frac{R_M}{z-iM}\right]
      =\frac L2\frac{z\,s(z)+i(R_M M-M^2-z^2)}{M^2+z^2}.
$$
上侧 $s(v+i0)=-i\sqrt{v^2-A^2}$，下侧号反。取导数乘 $i$ 的实部，分别得到 (2) 的 $d_+,d_-$。实点改成 $-v$ 时同一对值不变。

若 $H$ 的支撑在下根以下且有正余量，可缩小谱比邻域并选小常数 $a>0$，使在 $|x-v|\le a v$ 及 $0<t\le a v$ 上
$$
                 U(x-it)\le -d' t,\qquad
                         d'>\sup\operatorname{supp} H .
$$
这是因为缩放 $z/v$ 后的 $U/v$ 在裂缝的该侧对参数连续且光滑到边。上根以上同理有 $U(x+it)\le d''t$，其中 $d''<\inf\operatorname{supp}H$。重根处先把给定中心的 $A/v=1$ 稍微减小，再取邻域。此时 $2j=L R_M$ 不再精确，但原函数导数中含 $s'(v)$ 的项是
$$
       \left(\tfrac L2-\frac{j}{R_M+s(v)}\right)s'(v).
$$
因 $s'(v)=-v/s(v)$，而在中心 $2j/L=\sqrt{M^2+v^2}$，上式趋于 $-Lv/(2\sqrt{M^2+v^2})$，为实数，不改变极限的法向导数。于是两侧导数仍可逼近重根值。每次先固定稍小的 $A/v$，之后才缩小邻域并选择 $a$。

为证明 (3)，先假定下根情形。令 $T=C_N\log v$，按 Fourier 反演，
$$
             P F_H(v)=\int \widehat{(e^{T d}H)}(u)
                                   P F(v-u-iT)\,\frac{du}{2\pi}
$$
，其中 $\widehat h(u)=\int e^{-iud}h(d)dd$。当 $|u|\le a v$，(4) 及刚才的下半面界给 $C v^\theta (1+T)^2 e^{-(d'-\sup\operatorname{supp}H)T}$。在余处改用整函数的原多项式上盖和 $\widehat{(e^{Td}H)}$ 的任意阶快降，先固定 $C_N$ 足够大，再取分部次数足够大，即得 $O(v^{-N})$。上根情形用 $-T$ 代 $T$，余处保留 $e^{LT}$。一般支撑在每个小邻域可分为上下两块，对 $K$ 取有限覆盖即证。

## 调制射线取等

取[有限质量稿 (8)](pair.md#两端的位移)的内段点，先令两端横窗缩小使 $L\to r$，下式是对应的中心比值。取 $0<\alpha<1,\ \alpha\ne w$。在左、右权 $1-w,w$ 的两原子读数上，换轴后的质量比和自旋比为
$$
  m=\frac{|w-\alpha|}{\sqrt{w(1-w)}},\qquad
     \frac{2j}{rv}=\operatorname{sgn}(w-\alpha)
                     \frac{w+\alpha-2w\alpha}{\sqrt{w(1-w)}} .
$$
因而
$$
 \boxed{\quad
    \frac{4j^2}{r^2v^2}=m^2+4\alpha(1-\alpha)
                      =m^2+1-(1-2\alpha)^2 .\quad}                 \tag{5}
$$
特别 $\alpha=1/2$ 恰好达到 (1) 的边界。记 $d_0=\sqrt{m^2+4\alpha(1-\alpha)}/2$。若 $w>\alpha$，则
$$
     \frac{\ell'}r
       =\frac{\alpha^2(1-w)}{(1-\alpha)^2w+\alpha^2(1-w)}
       =\frac{m^2+2\alpha-2m d_0}{2(1+m^2)} .
$$
将 (5) 代入 (2) 得 $\sqrt{1-(\kappa^2-1)m^2}=|1-2\alpha|$，故 $\ell'=d_-$ 于 $\alpha<1/2$，$\ell'=d_+$ 于 $\alpha>1/2$。$w<\alpha$ 时用 $w\mapsto1-w,\ \alpha\mapsto1-\alpha$ 及负行反射。两侧均取等，未越过允许区间。这里的中心比值不涉及把有限横窗的 $L$ 直接当作每个样本的 $r$。

## 两个正质量的检验

采用 [glide 二粒子模型 (1)–(4)](../glide/threshold.md)。取 $m_1,m_2\in[1,2]$，$c\le M/v=m\le C$，$v\to\infty$，固定 $0<\alpha<1$。该稿的有序波在右粒子的份额和动量为
$$
       w(\phi)=\frac{E_2-Q\cos\phi}M,\qquad
          k_2(\phi)=v w(\phi)+Q\sin\phi ,
$$
其中 $E_2/M=1/2+O(v^{-2})$，$Q/M=1/2+O(v^{-2})$。在 $k=v$ 载波下，乘位移窗 $H(\ell-\alpha r)$，记 $h_\eta(r)=\int\eta(y,y+r)dy$。第 $j$ 行是
$$
 \frac1{2\pi}\int e^{ij\phi}
          \int h_\eta(r)H((w(\phi)-\alpha)r)
                     e^{-ir(k_2(\phi)-\alpha v)}dr\,d\phi .
$$
取 $H=1$ 也允许。令 $\phi_+$ 是满足
$$
     1-\cos\phi+m\sin\phi=2\alpha,\qquad
                    \sin\phi+m\cos\phi>0
$$
的唯一圆周点，$w_+=(1-\cos\phi_+)/2$，$r_j=j/(v d_0)$。则在 $j/v$ 的任意正紧段上，对称化后的正偶数行满足
$$
 \boxed{\quad
  [b_{\alpha,H}(v)]_j=
        \frac{e^{ij\phi_+}}{v d_0}\,
                  h_\eta(r_j)H((w_+-\alpha)r_j)+O(v^{-2}).
       \quad}                                                       \tag{6}
$$

确实 $k_2/v-\alpha$ 有两个互相分离的单零点，其位置为上述方程的两个根加 $O(v^{-2})$，导数为 $\pm d_0+O(v^{-2})$，$d_0$ 有正下界。离根区间在 $r$ 上分部，负导数根附近在 $\phi$ 上分部，均为任意逆幂小。在正导数根附近取 $s=k_2-\alpha v$，逆函数有
$$
        \phi=\phi_++s/(v d_0)+O((1+s^2)/v^2),\qquad
     d\phi/ds=1/(v d_0)+O((1+|s|)/v^2).
$$
积分 $r$ 后的函数及对 $w$ 求导的各项对 $s$ 一致快降，故相位和振幅的替换误差总为 $O(v^{-2})$，主项由 Fourier 反演得到。对交换项，交换两质量后作 $\phi\mapsto\phi+\pi$，首项不变且多出 $(-1)^j$。偶数行得 (6)。由正紧质量比和正偶行上的 Riemann 和，只要对应 $h_\eta,H$ 在目标射线非零，就有常数阶的平方范数下限。

最后由定义方程 $w_+=(m^2+2\alpha-2m d_0)/(2(1+m^2))$，而 $r_j$ 的关系就是 (5)。因此连 $\alpha=1/2$ 的重根也在固定的两个正质量上取到。这里验证的是渐近边界和非零量级，不是实际 Ising 模型具有自由二粒子谱。若要从这些射线继续排除内段缺陷，须再使用额外的磁场或应力条件。

## 版本

上游 Git blob 短号为端点边界 941cf1ef5fd8、有限质量 e44d09a18926、二粒子模型 2f5e7c35e150。其余逐切线前提见所引各稿。

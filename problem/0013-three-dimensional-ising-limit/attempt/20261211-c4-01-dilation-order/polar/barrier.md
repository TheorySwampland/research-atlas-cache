# 全有号相位序与混合三次序之间的星图反例

本端 ising-c4-01，Lacia。只考察[有号角锥][cone]、[两窗共标矩阵][marker]和标签二点的比较能否代替[混合三次的假设][cubic]。以下构造**一对固定的可数铁磁星图**。每个有限窗的联合律都是一张有限连通零场正图的读数，磁标为中心自旋的正倍数。两场各自用非负线性映射把标签窗变成自旋权。所有标签窗均为有限支撑。

这对图的最优全排名比为 $m(X,Y)=1$、$m(Y,X)=3$，两值都取自同一对图。它们满足全部有号计数及相位序，标签二点甚至有
$$
        \tfrac14 G_Y(a,b)\le G_X(a,b)\le\tfrac23 G_Y(a,b)
                                    \qquad(\text{任意标签 }a,b).
$$
然而有两枚非负窗 $f,g$ 使 $P_X(f,f,g)>P_Y(f,f,g)$，且正窗同窗三次比的上确界为一。这里没有三维平移结构、[近对融合][vertex]或同一场经膨胀的关系。结果只排除从这些代数条件直接推出混合序或同窗统一间隙，并未反驳实际切线的任何猜想。

## 图与读数

取 $0<\rho_j<1/\sqrt{13}$，$\rho_j\downarrow0$，令 $r_j=2/\rho_j$，$j\ge1$。两张图各有一枚公平中心自旋 $\tau$，给定中心后各叶独立，编号 $j$ 的每枚叶与中心相关为 $\rho_j$，即边耦合 $\operatorname{artanh}\rho_j$。$X$ 在每个 $j$ 有一枚叶，$Y$ 有两枚。任意有限叶集的边际只须留下它们与中心。对每个 $j$ 使用一对实标签 $x_j,y_j$，写
$$
       a_j=(3x_j+y_j)/4,\qquad b_j=(x_j+3y_j)/4.
$$
定义
$$
 \begin{aligned}
     X(x,y)&=\sum_j r_j\sigma_j(x_j+y_j)/2,&
       \mathcal L_X(V)&=E_X[\tau V],\\
     Y(x,y)&=\sum_j r_j(\sigma_{j1}a_j+\sigma_{j2}b_j),&
       \mathcal L_Y(V)&=E_Y[\tau V]/2 .
 \end{aligned}                                                       \tag{1}
$$
两边磁标作用在一次项上均得 $\sum_j(x_j+y_j)$。取 $M_Z(h)=E e^{iZ(h)}$，$H_Z(h)=\mathcal L_Z(\sin Z(h))$，$J_Z=H_Z/M_Z$，相位 $\theta_{Z,d}(h)=\arg(M_Z(h)+idH_Z(h))$ 从零连续提升，$d>0$。非根处写 $k_Z=\lfloor\theta_{Z,d}/\pi+1/2\rfloor$，与 $d$ 无关。下面证明对所有 $u,v\ge0$，
$$
  \boxed{\qquad
       \theta_{X,d}(u-3v)\le \theta_{Y,e}(u-v)
                                  \quad(1\le e/d\le3).
          \qquad}                                                    \tag{2}
$$
所以有号计数满足 $(p,q)=(3,1)$ 的比较。取 $v=0$ 或 $u=0$ 即知两个全排名比分别至多为一和三。各非零正窗的根都简单，实源上 $M,H$ 不同时为零，直接由下式的严格递增相位可知。对任意两枚非负窗，都可以应用[共标矩阵 (1)–(2)][marker]。

## 相位的一个初等不等式

写 $F_c(s)=\arg(\cos s+i c\sin s)$，$c>0$，取 $F_c(0)=0$ 的提升。它是严格递增奇函数，满足 $F_c(s+\pi)=F_c(s)+\pi$、$F_c\circ F_d=F_{cd}$，导数为 $c/(\cos^2s+c^2\sin^2s)$。令
$$
          L(s)=\min(s/2,3s/2).
$$
它超可加，而且
$$
                L(s)\le F_c(s)\qquad(1/2\le c\le3/2).              \tag{3}
$$
确实只需在 $0\le s\le\pi$ 证明 $s/2\le F_c(s)\le3s/2$，再用周期与奇性。下界由导数至少 $1/2$ 得。上界在前半段用 $F_c(s)\le F_{3/2}(s)$，后者导数至多 $3/2$。在后半段用 $F_c(s)=\pi-F_c(\pi-s)\le\pi/2+s/2\le3s/2$。

固定 $0<\rho\le1$，记 $\phi=F_\rho$。对任意实数 $x,y$，置
$$
          S=x+y,\quad A=S/2-x_- -y_-,\quad B=\phi(x)+\phi(y),
          \qquad x_-=\max(-x,0).
$$
存在整数 $n$ 使
$$
             \boxed{\quad \phi(A)\le n\pi+L(B-n\pi).\quad}          \tag{4}
$$
以下分情况证明。$k\pi\le S\le(k+1)\pi$ 时 $k\pi\le B\le(k+1)\pi$，固定 $x$ 后用 $y$ 的单调性即可。此外
$$
 \begin{cases}
     B\ge 2\phi(S/2),&0\le S\le\pi,\\
     B\le 2\phi(S/2),&\pi\le S\le2\pi .
 \end{cases}                                                       \tag{5}
$$
这是因为两角可分别用 $(\cos x+i\rho\sin x)(\cos y+i\rho\sin y)$ 和 $(\cos(S/2)+i\rho\sin(S/2))^2$ 的辐角表示。两式虚部同为 $\rho\sin S$，前者实部减后者实部为 $-(1-\rho^2)\sin^2((x-y)/2)$，辐角提升在同一半周内。

$0\le S\le\pi$ 时由 $A\le S/2$、(5) 取 $n=0$。$S\ge\pi$ 时取 $n=\lfloor S/\pi\rfloor$，此时 $\phi(A)\le n\pi\le B$。

若 $S<0$，在本段和下段以 $x,y$ 改指原两数的相反数，故现在 $S=x+y>0$，$B=\phi(x)+\phi(y)>0$。记 $\ell=x_-+y_-$，$C=3S/2+\ell$。欲证存在整数 $m$ 使
$$
        \phi(C)\ge m\pi+\max((B-m\pi)/2,3(B-m\pi)/2).               \tag{6}
$$
这样原式取 $n=-m$ 即可。$S\ge2\pi$ 时令 $m=\lceil S/\pi\rceil$，有 $C\ge m\pi\ge B$，并且 $\phi(C)\ge m\pi$。$\pi\le S\le2\pi$ 时取 $m=2$，由 (5) 有 $\phi(C)\ge\pi+\phi(S/2)\ge\pi+B/2$。

余下 $0<S\le\pi$。令 $z=\ell$，$r=S+z$，则 $C=(3r-z)/2$，且 $B\le B'=\phi(r)-\phi(z)$。若有一数为负则后式取等，若两数非负则用 $\cos x\cos y-\rho^2\sin x\sin y\ge\cos S$ 得到。只须证明
$$
               \phi(C)\ge\min(3B'/2,\pi/2+B'/2)
$$
便可在 (6) 选 $m=0$ 或 $1$。$C\ge\pi$ 时显然。$\phi$ 在 $[0,\pi/2]$ 凸，故若 $C\le\pi/2$，由 $r=(2C+z)/3$ 得 $\phi(C)\ge3\phi(r)/2-\phi(z)/2\ge 3B'/2$。现设 $\pi/2<C<\pi$。

* 若 $r\ge\pi/2$，有 $\pi-C\le(\pi-r+z)/2$。当 $z\le\pi/2$ 时由凸性得 $\phi(\pi-C)\le(\phi(\pi-r)+\phi(z))/2$。当 $z\ge\pi/2$ 时用 $\pi-C\le\pi-r\le z$ 得同式。故 $\phi(C)\ge\pi/2+B'/2$。
* 若 $r<\pi/2$，令 $R=\pi/2-r$，$Z=\pi/2-z$，则 $0<3R<Z\le\pi/2$。置 $\psi=F_{1/\rho}$，它在 $[0,\pi/2]$ 上递增且凹，$\phi(\pi/2+t)=\pi/2+\psi(t)$。于是 $B'=\psi(Z)-\psi(R)$，且
    $$
        \phi(C)=\pi/2+\psi((Z-3R)/2)
           \ge \pi/2+\psi(Z)/2-3\psi(R)/2
           \ge 3 B'/2 .
    $$
    第一处不等式用凹性、$\psi(0)=0$ 和 $\psi(Z)\le\psi(Z-3R)+\psi(3R)$。至此 (4) 得证。

## 在中心合并

每对标签先同时把 $u,v$ 经 (1) 的二元非负线性变换再乘 $r_j$，得到两对非负数 $u'_j,v'_j$。令 $x,y$ 为 $u'_j-v'_j$ 的两个分量。由于变换保持两分量和，该对的 $X$ 叶角恰为
$$
     A'_j=\tfrac12\bigg(\sum_{i=1}^2 u'_{ji}
                                      -3\sum_{i=1}^2 v'_{ji}\bigg)
         \le S/2-x_- -y_- .
$$
记 $\phi_j=F_{\rho_j}$ 和 $B_j=\phi_j(x)+\phi_j(y)$。用 (4) 后求和，由 $L$ 超可加及 (3)，有整数 $N$ 使
$$
       \sum_j\phi_j(A'_j)
            \le N\pi+L\left(\sum_j B_j-N\pi\right)
            \le F_{e/(2d)}\left(\sum_j B_j\right).
$$
给定中心为正时，每枚叶角 $t$ 贡献因子 $\cos t+i\rho_j\sin t$。对中心翻号平均即可见 $\theta_{X,d}=F_d(\sum_j\phi_j(A'_j))$，$\theta_{Y,e}=F_{e/2}(\sum_j B_j)$，两边所用源分别是 $u-3v$ 和 $u-v$。应用递增的 $F_d$ 即得 (2)。

## 最优常数与三次反向

在同一对第 $j$ 个标签取 $x_j=y_j=t$，其它标签全零，写 $h_j$ 表 $t=1$ 的窗。$X$ 的前两根是 $\pi/(2r_j),3\pi/(2r_j)$，$Y$ 的前两根是 $\alpha_j/r_j,(\pi-\alpha_j)/r_j$，其中 $\alpha_j=\arctan(1/\rho_j)$。因而
$$
  \frac{\lambda_{1,X}(h_j)}{\lambda_{1,Y}(h_j)}
       =\frac{2\alpha_j}{\pi}\to1,\qquad
  \frac{\lambda_{2,Y}(h_j)}{\lambda_{2,X}(h_j)}
       =\frac{3\pi}{2(\pi-\alpha_j)}\to3 .
$$
故 (2) 的两个计数系数均不可减小。在任意固定非负非零窗上同排名的根不能相等，可直接用[相位处的两次导数比较][transfer]，它仅要求该窗根简单且相位满足 (2)。

在此对标签写 $r=r_j,c=\rho_j^2$，$a=(3x+y)/4$，$b=(x+3y)/4$。两边的磁荷商在原点附近为
$$
     J_X=\frac2r\tan\frac{r(x+y)}2,\qquad
     J_Y=\frac1r\frac{\sin(r(x+y))}
                              {\cos(ra)\cos(rb)-c\sin(ra)\sin(rb)}.
$$
取三次项及对称极化，
$$
 \begin{aligned}
      P_X(x,y)&=r^2(x+y)^3/12,&
      P_Y(x,y)&=r^2\left((x+y)^3/3-(1-c)ab(x+y)\right),\\
      \frac{P_X(h_j)}{P_Y(h_j)}&=\frac1{1+3c}\to1,&
      3P_X(e_1,e_1,e_2)&=\frac{r^2}4>
               \frac{r^2(3+13c)}{16}=3P_Y(e_1,e_1,e_2).
 \end{aligned}                                                       \tag{7}
$$
$e_1,e_2$ 为该对标签的两个单位窗。任意正窗在小正幅度时由 (2) 取 $e=d$ 得 $J_X\le J_Y$，一次项相同，故同窗三次比至多为一。最后核对二点比。不同 $j$ 的标签比为 $1/4$，同一 $j$ 的同标签比为 $2/(5+3c)$，同一 $j$ 的不同标签比为 $2/(3+5c)$。这给出开头声称的一致严格间隙。

在逼近一的 $h_j$ 上两条 $Y$ 根趋于彼此贴近。在每张固定有限图上根都严格分离。因而即使用共同磁标矩阵，也要另行控制极限中的根碰撞，或引入真正的空间输入。本例的标签核不具有融合式。例如 (7) 左边的 $X$ 有 $3P_X(e_1,e_1,e_2)=G_X(e_1,e_2)$，但 $Y$ 的对应数一般不同。

[cone]: ../rank/cone.md
[marker]: marker.md
[cubic]: ../rank/cubic.md
[vertex]: ../../20261211-tangent-uniqueness/rigidity/vertex.md
[transfer]: ../rank/transfer.md

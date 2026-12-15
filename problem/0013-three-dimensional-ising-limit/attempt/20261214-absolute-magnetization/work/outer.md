# 外圆和活动帽相切处的正弦尾

接[双直边环 (5)–(13)](loop.md)。采用[固定场的保角搬运](../../20261214-fixed-point-subtraction/work/inversion.md)、[直臂曲率](../../20261214-fixed-point-subtraction/work/curvature.md)、[直扫整份恢复](../../20261214-fixed-point-subtraction/work/restore.md)、[凸体方向下盖](tangent.md)及其候选前提。此页先在直扫**全部**饱和的原格列 $N\to\infty$ 上工作。具体取 $Y_{\log N}\to Q$，$Q$ 伸缩固定且满足[公切线 (1)](tangent.md)，并要求
$$
        N L(Ns)\longrightarrow i_Q(2s),\qquad
        N i_{\rm lat}(2Ns)\longrightarrow i_Q(2s)
                          \quad\text{在每个正紧段的一范数中}.          \tag{1}
$$
特别[直扫饱和稿](../../20261214-fixed-point-subtraction/work/saturate.md)中的全部有限伸长和分片成立。下文用物理长度，$S_N(E)$ 指 $NE$ 的平均格熵，$d_N$ 同理。以 $\mathfrak h_N(E;i)$ 表放大 $N$ 后的有根熵增，$h(Nr)$ 是半径 $Nr$ 的盘值。所有比较先按同一有根随机格进行。

## 目标

摆放活动帽使下接点为原点，内侧向上。帽盘 $D_r$ 的中心为 $(0,r)$，用
$$
              z_\phi=(r\sin\phi,r(1-\cos\phi))
$$
记根。$r,R$ 在正紧段上，$B=R+2r$，直长 $l=o(1)$ 取物理单位。环角记作 $\psi$。仍取 $3\pi/8\le\psi\le\pi/2$。则
$$
 \boxed{\quad
 \lim_{\delta\downarrow0}\limsup_N
   \int_{r_-}^{r_+}N^2r^2\int_0^\delta
          \sin\phi\,[h(Nr)-\mathfrak h_N(\Omega_\psi;z_\phi)]
                                           \,d\phi\,dr=0 .
       \quad}                                                       \tag{2}
$$
这里 $R,\psi,l$ 也可随 $r,N$ 变，只须有上述统一几何。因 $D_r\subset\Omega_\psi$，被积差非负。换成[闭环 (13)](loop.md)中从圆头条作参考的 $e_\psi$ 只会减小。换元是 $\phi=\pi-\theta$。不在此处断言反曲率的另一端也满足 (2)。

## 固定场中的小凸起

先取一枚半径 $\rho$ 的盘 $D$，圆心 $(0,\rho)$，$\rho$ 在正紧段中。下接点为零。设 $A_\epsilon$ 在盘外，满足
$$
       0<x<C\epsilon,\qquad 0\le y\le Cx^2 .
$$
左片 $L$ 在盘外 $x<0$，且 $y\ge0$。另有 $P$ 在盘外，距零至少固定常数 $a>0$，可无界。记号 $LP$ 表它们的并。则
$$
                 d_Q(A_\epsilon:LP\mid D)=o(\epsilon)              \tag{3}
$$
一致于这些片及 $\rho$。此处臂间允许相切。

给出适用的反演。用 $z=x+iy$，依次写
$$
       w=\frac z{1+i z/(2\rho)},\qquad
       \zeta=\frac{w-c\epsilon}{c\epsilon},\qquad
       Z=\frac{\zeta-i}{\zeta+i}.
$$
$c$ 是充分大的固定常数。合成后才使用保角搬运。$D$ 送到单位盘，所用极点不在四个区域中。对 $w$ 有
$$
    \operatorname{Re} w=\frac{x}{|1+i z/(2\rho)|^2},\qquad
    \operatorname{Im} w
           =\frac{y-|z|^2/(2\rho)}{|1+i z/(2\rho)|^2}.
$$
所以 $A_\epsilon$ 送到 $\zeta=-1+u-iv$，$0<u<1/2$，
$0\le v\le C'\epsilon u^2$。$L$ 在 $w$ 近零时也满足同样的抛物上盖，但 $u<0$。更确切地，只要 $|w|$ 足够小，有 $-\operatorname{Im}w\le |w|^2/(2\rho)$，可把虚部平方吸收得 $-\operatorname{Im}w\le C(\operatorname{Re}w)^2$。其余 $L$ 和全部 $P$ 有 $|\zeta|\ge c_a/\epsilon$，因为 $|z|\ge a$ 时 $|w|$ 有正下盖。

$Z$ 的实部符号为 $|\zeta|^2-1$ 的符号。因此 $A_\epsilon$ 落在左侧，另两片落在右侧。写 $b=\operatorname{Re}\zeta$，则
$$
   |\operatorname{Im} Z|=\frac{2|b|}{b^2+(1-v)^2},
           \qquad |Z|^2-1=\frac{4v}{b^2+(1-v)^2}.
$$
近接点两片有 $(|b|-1)^2=u^2\ge 2v-v^2$，所以 $|\operatorname{Im}Z|\le1$。横向伸长量为
$$
 |\operatorname{Re}Z|-\sqrt{1-(\operatorname{Im}Z)^2}
       \le \frac{4v}{\big||\zeta|^2-1\big|}
       \le C\epsilon .
$$
最后一步在 $u<0$ 用 $|\zeta|^2-1\ge2|u|+u^2$，在 $u>0$ 用 $1-|\zeta|^2\ge u$。远片则有 $Z=1+O_a(\epsilon)$。故两边确在相反的 $O_a(\epsilon)$ 直臂内。用固定场的保角搬运、端点单调性和
$d_Q(1;v,v)=2F_Q(v)-F_Q(2v)=o(v)$，即得 (3)。无界区域只用内部探头穷尽。极点在变换前的 $w$ 坐标为 $c\epsilon(1-i)$，落在近接点允许的抛物带以外。

## 固定一条公切线的扫动

取小固定 $a>0$，另取小固定 $b_0>0$ 使 $2b_0<r_-$。从盘 $D$ 出发，
$$
 \begin{split}
     0\le s\le b_0\epsilon,\qquad
     r_s=\rho-s/\epsilon,\qquad
     D_s=D_{r_s}((s,r_s)),\\
     K_s=\bigcup_{0\le v\le s}D_v,\qquad A_s=K_s\setminus D,\qquad
     L=(D+[-a,0]e_x)\setminus D .
 \end{split}
$$
$K_s$ 是两个端盘的凸包，$K_s\subset D+[0,s]e_x$。若 $z=(x,y)$ 在 $D_s\setminus D$，则
$$
            0\le x^2+y^2-2\rho y<2s x-s^2-2sy/\epsilon .
$$
故 $0<x\le C\epsilon,\ 0\le y<\epsilon x$。又在盘外，故 $y\le C x^2$。全翼 $A=A_{b_0\epsilon}$ 符合 (3)。新站在
$$
    z_{s,\phi}=(s+r_s\sin\phi,r_s(1-\cos\phi)),\quad
    v_\epsilon(\phi)=\sin\phi-(1-\cos\phi)/\epsilon>0
$$
处首次进入，$0<\phi<2\arctan\epsilon$。这由端盘的仿射插值或每一点的可用时间是区间即得。入站面积元为 $N^2r_s v_\epsilon(\phi)\,ds\,d\phi$。特别 $\phi\le\epsilon/2$ 时 $v_\epsilon\ge\frac12\sin\phi$。相对 $D_s$ 的扫动损失
$$
   \mathcal E_N=S_N(D)+
       N^2\int_0^{b_0\epsilon}r_s h(Nr_s)\,ds
                        \int(v_\epsilon)_+\,d\phi
                         -S_N(K_{b_0\epsilon})
$$
非负。下文 $\rho$ 在覆盖 $[r_-,r_++b_0]$ 的固定正紧段平均。则
$$
      \lim_{\epsilon\downarrow0}\limsup_N
                  \epsilon^{-1}\int\mathcal E_N\,d\rho=0 .          \tag{4}
$$

核对 (4)。小帽半角 $\theta=\arctan\epsilon$，周长变化 $2b_0(\tan\theta-\theta)$，恰等于 $\int ds\int(v_\epsilon)_+d\phi$。扫动参考值扣周长后与 $b(N\rho)$ 的差，按 (1) 在固定 $\epsilon$ 下对 $\rho$ 积分趋零。还需给最终凸包的余熵下盖。按[一圈复制 (5)](tangent.md)的证明，复制 $2n$ 份全翼，$n=\lfloor\pi/(2\theta)\rfloor$。对所得凸体从 $D_{\rho-b_0}$ 出发沿线段和延长。沿该路径，各中间体与相应盘的物理 Hausdorff 距离为 $O(\epsilon^2)$。由[方向下盖 (4)](tangent.md)的序列版本，方向导数的负部在乘 $N$ 后，先对 $N$ 取上极限再送 $\epsilon\downarrow0$，一致趋零。否则可抽 $\epsilon_j\downarrow0,\ N_j\to\infty$ 反例。由于总线段长度物理单位为 $O(1)$，复制体余熵至少为 $b(N(\rho-b_0))-o(1)$。由 (1)，此盘余熵与 $b(N\rho)$ 差趋零。再除 $2n$ 得单凸起下盖 $-o(\epsilon)$。证明没有使用趋于一的锥斜率的一致有界常数。


## 整份远部的恢复

令 $J=D L$，即不含右扫新片的长 $a$ 的圆头条。固定充分小的 $c>0$，置
$$
           U=B(0,(1+2c)a),\qquad P=U^c\setminus J .
$$
此处先选 $c$ 及 $a$，再使 $\epsilon\ll ca$。将 (2) 的实际环段平移，使前端帽与 $D_s$ 重合，下接点移到 $(s,0)$。用 $\Omega(s)$ 记这一图，实际直长为 $l=o(1)$。则对充分大 $N$，
$$
                        \Omega(s)\subset K_s L P .                 \tag{5}
$$
只需在 $U$ 内核对。对 $x\ge s$，给定图在这里完全由 $D_s$ 封住。$-a\le x\le s$、$0<y<(1+2c)a$ 的矩形已被扫过。$x<-a$ 时，实际环段的外圆下边在
$$
             y=B-\sqrt{B^2-(x-s+l)^2}\ge c_1 a^2 ,
$$
因为 $l=o(1)$，而 $B=R+2r_s$ 有固定上界。圆头条 $J$ 左帽的下边在
$$
             y=\rho-\sqrt{\rho^2-(x+a)^2}\le C_1 c^2 a^2 .
$$
先取 $C_1c^2<c_1$，再取 $a$ 使 $U$ 只遇到此处的边，即得 (5)。**正是外圆离开切线时进入盘的一侧**，才让 $P$ 的起点能越过左直边。若另一侧的弧反而离开盘，此处最后两个不等式不能互换。

按 (5)、单根强次可加性和先行加入 $L,P$ 后的扫入链式，有
$$
\begin{split}
  &N^2\int_0^{b_0\epsilon}r_s\,ds
      \int_0^{\epsilon/2} v_\epsilon(\phi)
        [h(Nr_s)-\mathfrak h_N(\Omega(s);z_{s,\phi})]\,d\phi\\
  &\qquad\le\mathcal E_N+d_N(A:L\mid D)+d_N(A:P\mid J).             \tag{6}
\end{split}
$$
在 $A$ 内的根从不属于 $L,P$。比较时可以把右侧的角窗口放到全部激活角，因为每个新站相对整枚当时盘的损失非负。平移转角平均的链式等于这里的面积积分。即使 $\Omega(s)$ 随 $s$ 无规则变化，根比较也只逐点用 (5)。

第一项条件量有[直臂取片](../../20261214-fixed-point-subtraction/work/saturate.md)的传递，因 $A$ 在长 $b_0\epsilon$ 的右直臂内，左臂是 $L$。初盘加上小凸起或左臂后均为普通凸体，两个都加后下边的直线延长，仍是普通图。第二项用[正曲率切口](../../20261214-fixed-point-subtraction/work/restore.md)传递。具体分隔圈可取半径 $(1+c)a$ 的同心圆。右侧横过 $D$ 的真圆弧，左侧横过 $J$ 的**左半圆**真弧，未横过任何平直边。两端到分隔圈有正余量。$J$ 与 $P$ 的外接合仅在半径 $(1+2c)a$ 处有横切接头，均为正开角。$A$ 的两端是在已有盘边上的相切替换。因而用到的条件区域及其分别增加一片、两片的并都符合该稿的图形前提。传递的 $\rho$ 平均可先取子列使 (1) 几乎处处，辅助盘在固定区间内选取好半径。第一项的上盖为 $b_0\epsilon N L(N\rho)$，第二项的上盖可如[环段 (4)](loop.md)在固定半径区间内平均，故一范数意义足够。

极限两项之和按链式正是 $d_Q(A:LP\mid D)$，由 (3) 是 $o(\epsilon)$。结合 (4)，(6) 的右侧对 $\rho$ 积分为 $o(\epsilon)$，按先大 $N$ 后小 $\epsilon$ 的次序读。左侧在每个 $s$ 上作 $\rho\mapsto r_s$ 换元，保留 $r_-\le r_s\le r_+$，$s$ 的长度为 $b_0\epsilon$。由速度下盖和各半径正紧，除去该长度即得 (2)。

当只知道[宏观伸长取等](../../20261214-fixed-point-subtraction/work/logtable.md)时，(3) 和两项条件量的恢复仍有用。此时 (4) 中两枚盘余熵的差未必趋零。不能用本页的证明去掉 (1) 而保持同一结论。

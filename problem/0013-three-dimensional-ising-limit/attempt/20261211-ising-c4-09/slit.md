# 有号计数序的实轴等价式

本端 ising-c4-09。沿用 01 端[有号计数的二参数锥](../20261211-c4-01-dilation-order/rank/cone.md)，t13w [有号相位](../20261211-scale-rigidity/zero/phase.md)及 t13s [压强增长](../20261211-tangent-uniqueness/field/rayleigh.md)的候选前提。正实源两份相反伸缩的积分公式与 01 端同期的[有限图极限法](../20261211-c4-01-dilation-order/rank/real.md)和[穿孔平面分解](../20261211-c4-01-dilation-order/audit/real.md)重合，(3)–(4) 见其更强的[交错根稿 (4)–(7)](../20261211-c4-01-dilation-order/audit/transfer.md)。本页保留直接用 Jensen 及调和函数的证明和只读实点一处所有阶导数的等价式。以下可分别取两条任意正常数倍的实际切线 $X,Y$，不先设尺度律。

## 积分公式

$u,v\ge0$ 为紧支光滑源，不同时为零。对一枚场 $Z$，令
$$
   P_Z(h)=\log E e^{Z(h)},\qquad
   Q_Z(h)=\frac{\mathcal L_Z(e^{Z(h)})}{E e^{Z(h)}},\qquad
   W_Z(z;u,v)=\sqrt z\,u+v/\sqrt z .
$$
用正轴取正值的平方根，$W$ 的下标只提示将用哪一枚场。令 $d\ge0$，
$$
 \begin{aligned}
  F_{Z,d}(z;u,v)&=P_Z(W_Z(z;u,v))+
                         \log(1+d Q_Z(W_Z(z;u,v))),\\
  E_{Z,d}(s;u,v)&=
     \begin{cases}
       \theta_{Z,d}(\sqrt s\,u-v/\sqrt s)/\pi,&d>0,\\
       k_Z(\sqrt s\,u-v/\sqrt s),&d=0 .
     \end{cases}
 \end{aligned}
$$
$\theta_{Z,d}$ 为 $M_Z+i d H_Z$ 的连续相位，$k_Z$ 为有号穿越整数。$d=0$ 时忽略离散根点。则在 $\mathbb C\setminus(-\infty,0]$ 上取实轴为实的对数，有
$$
 \boxed{\quad
    F_{Z,d}(z;u,v)-F_{Z,d}(1;u,v)
          =\int_0^\infty E_{Z,d}(s;u,v)
             \left(\frac1{1+s}-\frac1{z+s}\right)ds .
 \quad}                                                             \tag{1}
$$
等价地，$F'_{Z,d}(x)=\int E_{Z,d}(s)(x+s)^{-2}ds$。将 $W_Z$ 在 $x=1$ 的两项相加、相减，得到
$$
 \boxed{\quad
     m_Z(u+v)[u-v]+\frac{d\, b_Z(u+v)[u-v]}{1+d Q_Z(u+v)}
                =2\int_0^\infty\frac{E_{Z,d}(s;u,v)}{(1+s)^2}ds .
 \quad}                                                             \tag{2}
$$
$m=DP$，$b=DQ$。左边源非负，探针可以有号。

## 证明

$\sqrt z,1/\sqrt z$ 的实部均正，所以由[有号相位 (4)](../20261211-scale-rigidity/zero/phase.md)和对称性，配分非零且磁荷实部正。$z$ 从上侧趋于 $-s$ 时，$W$ 趋于 $i(\sqrt s\,u-v/\sqrt s)$。因此 $F$ 的虚部边值为 $\pi E(s)$。连续提升的分支可把窗同时乘 $0\le a\le1$ 检验。$d>0$ 时极限乘积处处非零，$d=0$ 时在终点非根处令 $d\downarrow0$，因 $\arg(1+d Q)$ 取在 $(-\pi/2,\pi/2)$，得到最近整数的 $\pi$ 倍。根沿 $s$ 是严格正方向穿越，故局部有限。

给出增长控制以免漏掉端点项。置 $T=|\sqrt z|+|\sqrt z|^{-1}$，写 $W=h+i a$。整个函数
$$
    B(t)=\tfrac12\big[E e^{Z(h+i t a)}+E e^{Z(h-i t a)}\big]
$$
在零处至少为一，在 $|t|\le2$ 上模至多为 $\exp(C_{Z,u,v}T^{4/3})$，因为绝对实源由 $3T(u+v)$ 盖住，用正偶矩及压强增长。由 Jensen 公式，在 $[0,1]$ 的零点数至多 $C T^{4/3}$。沿该段读配分辐角，每经过一个半奇数倍 $\pi$ 实部必为零。故 $|\Im P_Z(W)|\le C T^{4/3}$。另一个对数的虚部有界。同一界传给边值，即 $|E(s)|\le C(s^{2/3}+s^{-2/3})$。

(1) 右边的虚部为负半轴上的 Poisson 积分，在上半平面内有同一增长阶。具体地对 $s=|z|r$ 换元后，权为 $r^{\pm2/3}$ 和半径一半圆上的 Poisson 核，分 $r<1/2$、$1/2\le r\le2$ 和 $r>2$ 即可。两边虚部之差在实轴除零和离散点外为零，可以奇反射。有界的离散缺点可去，得到穿孔平面的调和函数。原点与无穷远均严格次线性增长，平面调和函数的圆周 Fourier 展开只可能留常数与 $\log |z|$，二者都不满足非零的奇反射。故虚部相等。实常数在 $z=1$ 确定，证毕。

## 正测度与实点矩阵

对给定 $p,q>0$ 及 $d,e\ge0$ 置
$$
   A(z)=F_{Y,e}(z;q u,v)-F_{X,d}(z;u,p v),\qquad
   \rho(s)=E_{Y,e}(s;q u,v)-E_{X,d}(s;u,p v).
$$
固定 $u,v$ 后下列四项等价。

* $\rho\ge0$ 几乎处处。
* $A$ 在开上半平面虚部非负。
* 对任意有限正实点表 $x_i$，矩阵 $(A[x_i,x_j])_{i,j}$ 半正定。这里 $A[x,y]=(A(x)-A(y))/(x-y)$，同点取导数。
* 只在 $x=1$ 取
  $$
         a_n=\frac{(-1)^n A^{(n+1)}(1)}{(n+1)!}\qquad(n\ge0).
  $$
  每个 $N\ge0$ 都有 $(a_{i+j})_{0\le i,j\le N}\succeq0$。

前两者的等价由 (1) 及边值。非负性给
$$
       A[x,y]=\int_0^\infty\frac{\rho(s)}{(s+x)(s+y)}\,ds .
$$
在实点型两侧各自作 $i,j$ 阶差商并送点列到一，再同余乘 $(-1)^i,(-1)^j$，得末项。反向，$a_n=\int(1+s)^{-n}\rho(s)(1+s)^{-2}ds$。这是推到 $[0,1]$ 的有限有号测度，多项式平方测试非负即足够。

因此 01 端[二参数可行性 (1)](../20261211-c4-01-dilation-order/rank/cone.md)等价于所有 $u,v$ 取 $d=e=0$ 时这套**只读正实场**的矩阵条件。若 $(p,q)$ 是不能单独再降低任一坐标的可行对，在任何共同短距极限上还可令 $d>0,\ 1/q\le e/d\le p$，由该稿 (4) 得同样的正性。当 $pq>1$ 且 $u,v$ 均非零时，$d=e=0$ 的 $\rho$ 在那些短距极限上按所引 (5) 在非空开区间严格正，故末项的每个有限矩阵都正定。

## 单窗的三次损失

取上段共同短距极限，仍记作 $X,Y$。置 $v=0$、$e=d/q$。对 $Z$ 记 $V_Z=E Z(u)^2$、$M=\int u$ 和
$$
     Q_Z(tu)=tM-t^3 T_Z+O(t^5).
$$
令 $d\to\infty$，在正实轴上得到
$$
   A_\infty(x)=P_Y(q\sqrt x\,u)-P_X(\sqrt x\,u)+
       \log\frac{Q_Y(q\sqrt x\,u)}{q Q_X(\sqrt x\,u)} .
$$
上面各式给出
$$
 \boxed{\qquad
    0\le A_\infty(x)\le
       x\left[\frac{q^2 V_Y-V_X}{2}-\frac{q^2 T_Y-T_X}{M}\right],
    \qquad
    0\le\frac{q^2T_Y-T_X}{M}\le\frac{q^2 V_Y-V_X}{2} .
 \qquad}                                                            \tag{3}
$$
事实上 $A_\infty(0)=0$，(1) 给每个 $d$ 的 $A$ 递增且凹，故极限仍然如此。用右导数即得第一式。$T$ 差非负也可由小根前的 $J_X(tu)\le J_Y(qtu)/q$ 直接读出。

还有一个精确的积分分解。令 $n_Z^\circ(t)$ 为 $\mathcal L_Z(\sin(tZ(u)))$ 在 $(0,t)$ 中的零点数。每个零点简单，且在配分相邻两正根之间各有一个，由[有号相位 (1)、(5)](../20261211-scale-rigidity/zero/phase.md)得出。因而 $E_{Z,d}(s;u,0)$ 在 $d\to\infty$ 时除离散点外趋于 $1/2+n_Z^\circ(\sqrt s)$。有
$$
 \frac{q^2 V_Y-V_X}{2}
   =\frac{q^2 T_Y-T_X}{M}+
      \int_0^\infty
         \big[n_Y^\circ(q\sqrt s)-n_X^\circ(\sqrt s)\big]\frac{ds}{s^2}.
                                                                    \tag{4}
$$
对 $A(1)$ 为基准的 (1) 先送 $d$，因额外对数辐角一致有界可用支配收敛。再对极限在 $0$ 取导数，计数差在小区间为零。若 $q^2 V_Y=V_X$，则同窗的全排名配分根及磁荷分子根都相等（按 $q$ 校准）。这是定窗约束，尚未得到跨窗统一的余量或 C。

# 固定外表后的首根阈值，由近表磁荷的增量读取

Lacia，ising-max-09。候选。用[同一近表 (1)](interior.md)（7aa77c7b）、[小球 (1)–(2)](jump.md)（81d5246e）、04 [分段 (1)–(3)](../../20261211-scale-information/contact/product.md)（1821504f）和 01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。此处允许外表有任意多枚近根。只在近表上要求固定首根余量。

## 阈值式

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，允许正常数倍。以下输入均为非负有界紧支体密度。取 $R\gg r$，$A,B,u,v$ 满足
$$
   \operatorname{supp} B\subset Q_R(o)^c,\qquad
    \operatorname{supp}(u+v)\subset Q_r(o),\qquad
      F(A+u),F(A+v)\le1-d,\qquad F(A+B+u)=1,
$$
$0<d<1$ 固定，$u\ne0$。允许 $A$ 穿过任意一份，也可延到远处。记
$$
                  I(c)=J(A+c)-J(A).
$$
存在 $\epsilon_d(r/R)\to0$，使
$$
 \boxed{\quad
 \begin{aligned}
   F(A+B+v)\le1&\quad\Longrightarrow\quad
                                 I(v)\le(1+\epsilon_d) I(u),\\
   F(A+B+v)\ge1&\quad\Longrightarrow\quad
                                 I(v)\ge(1-\epsilon_d) I(u).
 \end{aligned}\quad}                                               \tag{1}
$$
误差相对于旧增量，不要求它有任何下盖。不要求合表次根有隙、外表有磁荷上盖或两份替换按同一密度同比变换。

## 一个点同时看到两张表

先不要求余量。取 $a$ 和 $f=a+B$，$F(f)<1$，$B\ne0$。$z$ 与 $i$ 都在 $Q_{4r}(o)$ 且不同。置
$$
 q=q_z(a),\qquad Q=q_z(f),\qquad
       \Delta=Q-q>0,\qquad D=\frac{h_z(a)}{\Delta}.
$$
$D_i$ 同时改变 $a,f$ 上的同一位置。因 $\Gamma\ge G$，正增量确为正。有
$$
 \boxed{\quad
 \begin{aligned}
 \Gamma_{iz}(f)
   &=(1+O(\eta))
       \left[\Gamma_{iz}(a)
          +\Delta\,\frac{J_{iz}(a)}{h_z(a)}
          +\Delta^2\,\frac{h_i(a)}{h_z(a)}\right],\\
  |D_iD+h_i(a)|
   &\le C\eta h_i(a)
      \left(1+D\sqrt{\frac{\Gamma_{iz}(a)}
                                    {h_i(a)h_z(a)}}\right)^2 ,
 \end{aligned}\quad}                                               \tag{2}
$$
其中 $\eta=\eta(r/R)\to0$ 由同一近表 (1)，$J_{iz}=D_iD_zJ$。$D_iD$ 表示对标量 $D$ 的一次导数。

固定一行，在 $z$ 挖小孔。取任意 $0<p<1/Q$，在其中同装一枚更小的真球 $b$ 使 $J(b)=p$。小球 (1) 给两合表严格根前，因对整个填入路径 $1-p Q$ 给正下盖。分别将 $h_i$ 除以球方向响应相对于球自身磁荷的导数，即读
$$
                   \frac{h_i(f+b)}{D_b J(f+b)}D_b J(b)
$$
及 $a$ 的对应式。两式之比为 $1+O(\eta)$，用同一近表 (1) 于 $i$ 与球内每点并积分。当球缩为一点，按小球 (1)–(2)，表 $f$ 的读数趋于
$$
   (1-p Q)^2\frac{h_i(f)}{h_z(f)}
       +p(1-p Q)\frac{J_{iz}(f)}{h_z(f)}
       +p^2\Gamma_{iz}(f).
$$
$a$ 对应式把 $Q$ 换成 $q$ 并换底窗。先填回小孔，再令 $p\uparrow1/Q$，除以 $p^2$ 得 (2) 首式（必要时先固定任意严格 $p$）。只有每一行内部的极限用靠近根的真球，不要求跨行统一的严格余量。由于 $D_i\Delta=\Gamma_{iz}(f)-\Gamma_{iz}(a)$，微分 $D$，一次项恰抵消，得
$$
     D_iD+h_i(a)=
       -\frac{h_z(a)}{\Delta^2}\left[
         \Gamma_{iz}(f)-\Gamma_{iz}(a)
          -\Delta\frac{J_{iz}(a)}{h_z(a)}
          -\Delta^2\frac{h_i(a)}{h_z(a)}\right].
$$
用 $0\le J_{iz}\le2\sqrt{\Gamma_{iz}h_i h_z}$ 即得次式。没有微分相对误差。

## 按旧表从根倒走

取 $r=g_r=1$。令 $c=u$ 或 $v$，$a=A+t c,\ 0\le t\le1$。在 $2<|z-o|_\infty<3$ 取一个点，使
$$
     h_z((A+c)|_{Q_{16}(o)})\le C_d\qquad(c=u,v).
$$
固定体积平均有此上盖，因加一份固定小倍的均匀体标仍有余量，磁荷上盖用球质量和单腿正分式，正系数上盖导数。取 $N=h_z(A)\ge1$。有
$$
 \begin{aligned}
     & h_z(a)\asymp_d N,\qquad
         h_i(a)\asymp_d N\,h_i(a|_{Q_{16}(o)})\quad(i\in Q_1),\\
     &\frac{\Gamma_{iz}(a)}{h_i(a)h_z(a)}\le C_d/N^2,\qquad
                                  I(c)\le C_d N .
 \end{aligned}                                                      \tag{3}
$$
首项用 04 分段 (1) 末行沿 $c$ 积分，局部 $h_i$ 用稍大固定盒，径向导数与球质量上盖费用。第二项用 04 [共同外标 (3)](../../20261211-scale-information/contact/harnack.md) 及同倍层比较。第三项用 04 分段 (1) 首行、$z$ 的选取及前两式。最后直接沿 $c$ 积分第二项，$D_c J((A+c)|_{Q_{16}})\le C_d$。

在 $F(a+B)<1$ 时按 (2)，沿 $c$ 有
$$
            |D'(t)+I'(t c)|\le
                  C_d \eta\,(1+D(t)/N)^2 I'(t c),                 \tag{4}
$$
这里 $I'(t c)=d I(t c)/dt\ge0$。$D$ 随 $t$ 的记法沿此路径。先取 $c=u$。旧合表恰根，非空方向单增且首标记留数正，故 $t<1$ 均在首根前，$t\uparrow1$ 时 $Q\to\infty$，$D\to0$，因为 $a$ 始终有余量。首根的点方向严格性见[边层 (1)–(2)](rim.md)（702a92c0）。从此端向回积分，直到 $D$ 首次达 $3 C_d N$，其中 $C_d$ 取 (3) 最后一项的上盖常数。由 (4)，$\eta$ 充分小时 $D\le2 I(u)\le2 C_d N$，排除首次到达。故全段
$$
                         D(0)=(1+O_d(\eta))I(u).
$$
现在沿 $c=v$ 从同一起点走到终表或首根，先到者为准。由 (4) 在 $D\le3C_d N$ 中 $D$ 非增，故一直满足。若走到终表尚未到根，则 $I(v)\le(1+O_d(\eta))D(0)$；若在 $t_*\le1$ 碰根，则 $D(t_*)=0$，$I(v)\ge I(t_*v)=(1+O_d(\eta))D(0)$，$t_*=1$ 时也有对应上盖。得 (1)。换回单位时 $D,I$ 同乘同一因子。

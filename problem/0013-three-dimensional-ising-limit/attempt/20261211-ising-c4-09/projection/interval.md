# 从局部大侧读出两场排名的相对间隙

本端 ising-09，Lacia。候选推导。使用 01 的[截顶比较 (3)–(5)][cap]、[首端 (3)–(5)][mass]和[单场区间 (1)–(2)][interval]。单场区间用到 05 的[共同删根试验 (1)][net]与 01 的[穿源消去 (2)][erase]。这里的间隙在两场之间。不要求小窗支撑分离、物理方差一致有界、共用网格或排名有上限。

## 定标

取题定三维临界最近邻单位耦合、零场无限体积自由态的磁切线正倍数 $X,Y$，假设二点根在全部正距离双向可比。对非负非零光滑紧支体窗 $f$，$\lambda_{j,U}(f)$ 为场 $U$ 的第 $j$ 个正零点倒数，$F_U=\lambda_{1,U}$。取
$$
 M(c)=\sup_{f,j\,:\, F_Y(f)\le c\lambda_{j,Y}(f)}
                       \frac{\lambda_{j,X}(f)}{\lambda_{j,Y}(f)},
 \qquad b=\sup_f\frac{F_Y(f)}{F_X(f)},\qquad M(1)b>1 .
$$
$Z_n,W_n$ 是[截顶比较][cap]的共同短距极限对，允许共同重新选坐标与单位及取非零闭包。$g_W(1)=1$，$g_U$ 为相应二点根。$v_n\ge0$ 是有界体窗，支在固定有界盒内，不要求密度上盖一致。写 $Z,W,v,j,\rho$ 时省去 $n$。令
$$
         \lambda_{j,W}(v)=1,\qquad
              \delta=1-\lambda_{j,Z}(v)\ge0.
$$
在下文各自指定的 $X$ 单位下都有 $F_Z\le F_W$ 和 $J_Z(u)\le J_W(u)$ 于 $F_W(u)<1,\ u\ge0$。$J$ 是虚磁荷，规范为 $DJ(0)[u]=|u|$。只在 $W$ 要求以下任一条件。

* 固定 $\kappa,r_0>0$，所有 $n$ 足够大时 $\sup_x F_W(v|_{Q_{r_0}(x)})\le1-\kappa$。取 $\rho=1$。
* 取 $0<\rho_n\le1$。有固定 $s_0>0$ 和 $0<\kappa<1$，每个固定 $0<d\le s_0$ 下，对充分大 $n$、任意 $x$ 和 $d\le r\le s_0$，
  $$
    F_W(w|_{Q_r(x)})<1,\qquad
      F_W(w|_{Q_r(x)})>1-\kappa\ \Longrightarrow\ g_W(r)J_W(w|_{Q_r(x)})\le\epsilon,\qquad w=(1+\rho)v .       \tag{1}
  $$
  $\epsilon$ 取充分小，允许依赖二点根比较常数。$Q_r(x)$ 是最大范数半宽 $r$ 的盒。

若 $\delta=o(\rho)$，则在 $Z$ 侧用 $v/(1-\delta)$，固定型时余量可取 $\kappa/2$，移动型时宽度可取 $\rho/2$。这是因为 $(1+\rho/2)/(1-\delta)\le1+\rho$，每个限制窗都可在 $W$ 根前比较。若 $Z$ 的上盖窗在某一盒内超过 $1-\kappa$，$W$ 的上盖窗在那里也超过，故只须在所列的临界盒上用磁荷。固定型可先取统一的较小正宽度，使略增剂量后各局部首根仍有 $\kappa/2$ 的余量，所得常数允许依赖 $\kappa$。共同单位改成 $g_Z(1)=1$ 时同时反向改变窗质量，$\lambda$ 和 $gJ$ 不变。由[单场区间 (2)][interval]，$r_W=1,\ r_Z=(1-\delta)^{-1}$ 是两侧各自第 $j$ 根。存在 $p_Z,p_W\ge c_0\rho$，在两侧分别有
$$
  J_U(tv)=\frac{p_U}{r_U-t}\big(1+O(|t-r_U|/\rho)\big)
                  \quad(0<|t-r_U|\le c_0\rho),\qquad U=Z,W .       \tag{2}
$$
各自所列邻域不含其它根。这里 $p_U$ 按 $t$ 变量取正留数系数。相对误差来自 $-1/J$ 的正测度表示，允许留数趋零。

## 截顶区内部

固定 $1<c<\infty$，把 $X$ 除以 $M(c)$，仍记为 $X$，并用新单位重算 $b$。则 $M(c)=1,\ b>1$。设
$$
             F_W(v)<c,\qquad \tau=1-F_W(v)/c .
$$
对任意这样的序列，
$$
 \boxed{\qquad
      \liminf_n\frac{\delta}{\rho\tau}>0 .
       \qquad}                                                      \tag{3}
$$
全排名 $c=\infty$ 时取 $\tau=1$。仅用首根 $j=1$ 时即 $\delta\gtrsim\rho$。可变 $j$ 的 (3) 还允许把 $\rho\tau$ 换成
$$
                 L=\min\{\rho,\tau,p_W/D\},\qquad
              D=J_W((1+\tau/2)v/c),                               \tag{4}
$$
全排名置 $D=0$、$p_W/D=\infty$。要用 (4) 时只需先给 $W$ 应用单场区间。

反设 $\delta=o(L)$ 于子列，选 $\delta\ll s\ll L$，此处 $\ll$ 表比值趋零。两侧 $t=1-s$ 时计数同为 $j-1$，$t=1+s$ 时同为 $j$。由 (2)，
$$
        J_U((1-s)v)=(1+o(1))p_U/s,\qquad
       -J_U((1+s)v)=(1+o(1))p_U/s .
$$
在 $W$ 上这两者均大于 $c D$，且 $F_W((1+s)v)<c$。因此在第一处用[截顶比较 (3)][cap]中截顶允许的全部正比排名，在第二处用全部反向首根。先取宏观窗的上确界，得
$$
       p_Z\le(1+o(1))p_W,\qquad p_Z\ge(b-o(1))p_W ,
$$
矛盾。全排名时第一处可直接用[计数传递 (4)][transfer]，第二处用其反向全排名常数或仅其首根下界。严格条件及非根处的计数、磁荷均可先磨光体窗再传回。

最后 $D\le C/\tau$，因 $(1+\tau/2)(1-\tau)\le1-\tau/2$，用单腿正分式即可。所用 $|v|\le C$ 在两种输入下均成立。以固定小盒覆盖支撑，由 $F_W(v|_B)\le1$ 和[局部质量界 (3)][count]得到。故 $L\gtrsim\rho\tau$，证明 (3)。

## 只在一列值上看右增量

改把 $X$ 除以 $M(1)$，重算后 $M(1)=1,\ b>1$。取 $j=1$，不要求有固定截顶平台。对任意 $\epsilon_n\downarrow0$ 写 $m_n=M(1+\epsilon_n)$，则
$$
 \boxed{\qquad
      \liminf_n\frac{\delta_n+m_n-1}{\min(\rho_n,\epsilon_n)}>0 .
         \qquad}                                                   \tag{5}
$$
若否，取 $\delta+m-1\ll s\ll\min(\rho,\epsilon_n)$。由根前磁荷序在 $1-s$ 处有 $p_Z\le(1+o(1))p_W$。取 $h=(1+s)v$，则 $h$ 在 $W$ 与 $h/m$ 在 $Z$ 的计数均为一，$F_W(h)<1+\epsilon_n$。由正系数和 (2)，
$$
      J_W(h/(1+\epsilon_n))\le J_W((1-3s)v)
               =(1+o(1))p_W/(3s)<-J_W(h).
$$
[首端比较 (5)][mass]给 $J_Z(h/m)\le b J_W(h)$。由 $(1+s)/m-r_Z=(1+o(1))s$，再次矛盾。此处无需把 $J_W(h/(1+\epsilon_n))$ 的估计写成对总质量的绝对上盖，因而 (5) 的分母保住两宽度的较小者。

若 $m_n-1=o(\epsilon_n)$，还须检查它相对 $\rho_n$ 的大小。只在稀疏列上知道右下导数为零，不能任意指定比该列小得多的移动窗口。若 $M(1+\epsilon)=1+o(\epsilon)$ 对所有趋零参数成立，则令 $\epsilon_n=\rho_n$ 于趋零子列，固定宽度时再选 $\delta_n\ll\epsilon_n\downarrow0$，得到 $\liminf\delta_n/\rho_n>0$。以上只需在大侧 $W$ 验证局部条件。把 (1) 放在小侧 $Z$ 时，$W$ 的邻根可能进入测量区间，不能直接用 (2)。仍未给出无局部假设的比较。

[cap]: ../../20261211-c4-01-dilation-order/covariance/cap.md
[mass]: ../../20261211-c4-01-dilation-order/rank/mass.md
[interval]: ../../20261211-c4-01-dilation-order/rank/interval.md
[net]: ../../20261211-ising-c4-05/zero/net.md
[erase]: ../../20261211-c4-01-dilation-order/rank/erasure.md
[transfer]: ../../20261211-c4-01-dilation-order/rank/transfer.md
[count]: ../../20261211-c4-01-dilation-order/rank/count.md

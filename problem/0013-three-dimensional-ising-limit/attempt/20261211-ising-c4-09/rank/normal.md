# 在同一份近原窗上对齐根法向

本端 ising-09，Lacia。候选推导。处理 01 端[可数星图末段][leaf]提到的变分选点。采用该端[任意排名角域 (2)–(3)][sector]和[有界体窗的单根][measure]。只需固定窗中的弱星紧性，不必先在磁范数下补完测试空间。后半另接[位置折扣 (3)–(4)](mask.md)与[原质量稿 (3)](density.md#近端法向的集中)。

## 同一排名或两枚不同排名

取实际磁切线正倍数 $Z,W$，$F_Z\le C_* F_W$。对固定两个正排名 $j,k$ 假设全部非空非负有界紧支体窗均满足
$$
                     \lambda_{j,Z}(y)\le\lambda_{k,W}(y).
$$
也可以只在下述小邻域的窗上假设。特别，若 $F_Z\le F_W$，总可取 $k=1$，$j$ 任意。取 $F_W(f)=1$，$\lambda_{j,Z}(f)\ge c_*>0$，写
$$
       0\le\log\frac{\lambda_{k,W}(f)}{\lambda_{j,Z}(f)}\le\delta .
$$
令 $0<\rho\le1/2$ 任意，$\delta>0$ 充分小。则有 $(1-\rho)f\le v\le f$，使
$$
 \boxed{\begin{aligned}
     &F_W(f-v)\le\sqrt\delta,\qquad
       0\le\log\frac{\lambda_{k,W}(v)}{\lambda_{j,Z}(v)}\le\delta,\\
     &\|\alpha_{k,W,v}-\alpha_{j,Z,v}\|_{\rm TV}
                               \le C\sqrt{\delta}/\rho,\qquad
       \alpha_{i,U,v}(w)=D_{wv}\log\lambda_{i,U}(v).
 \end{aligned}}                                                     \tag{1}
$$
总变差范数取 $|w|\le1$ 的上确界。$C$ 只依赖 $c_*,C_*$。更精确地，有一枚集合 $E$，$F_W(f\mathbf1_E)\le\sqrt\delta/\rho$，使一切非负有界体测试 $h$ 只要支在 $\{f>0\}\setminus E$ 内，就有
$$
      D_h\log\lambda_{k,W}(v)
                 \le D_h\log\lambda_{j,Z}(v)+\sqrt\delta F_W(h).
                                                                    \tag{2}
$$
把 $\rho$ 取为 $\delta^{1/4}$ 可在相对扰动和两概率之差上同时得趋零的上盖。后者不要求支持直径、密度或总质量有共同上盖。

在 $(1-\rho)f\le y\le f$ 且 $F_W(f-y)\le r_0$ 上最小化
$$
          \mathcal L(y)=
                \log\frac{\lambda_{k,W}(y)}{\lambda_{j,Z}(y)}
                                      +\sqrt\delta F_W(f-y).
$$
其中 $r_0$ 为充分小的固定数，使由[逐排名 Lipschitz 上盖][sector]两枚倒根均大于 $c_*/2$。所用局部排名序只需在这个集合成立。令 $y=w f$，按 $L^\infty(f)$ 的弱星拓扑，此集紧且目标连续。确实对每份固定 $f$，共同有界密度及共同紧支下，二点型的核可在乘积测度中以有限个分离函数之和作一次范数逼近，由此弱星收敛给对应随机变量的二次均值收敛。按 Wick 上盖，特征函数在复紧集上一致收敛，故每枚固定排名的简单根连续，零窗处用方差上盖。所有这些传递均先固定当前试验。

取一枚最小点 $v$。与 $f$ 比较给 (1) 首行，故 $F_W(f-v)<r_0$。取 $E=\{v=(1-\rho)f,\ f>0\}$，由单调性有 $\rho F_W(f\mathbf1_E)\le\sqrt\delta$。若 $0\le h\le A(v-(1-\rho)f)$，对小 $s>0$ 以 $v-s h$ 比较。罚项增加至多 $s\sqrt\delta F_W(h)$，得到 (2)。将任意所给 $h$ 与该上盖取最小值，送 $A\to\infty$，用二点均值收敛和单根导数的连续线性传递即可去掉相对上盖。对 $0\le w\le1$，(2) 用 $h=wv\mathbf1_{E^c}$，在 $E$ 上只须用[角域 (2)][sector]给大侧法向上盖 $C F_W(f\mathbf1_E)$。故两法向差的正部总量至多为 $C\sqrt\delta/\rho$。两份总量同为一，得到 (1) 次行。

若令 $\rho=1$，仍保留 $F_W(f-y)\le r_0$ 约束，同一证明给 (2) 对 $\{v>0\}$ 上的所有方向成立，总变差上盖为 $C\sqrt\delta$。此时允许原质量有较大损失。若必须同时控制失去的原质量，可在罚项中把 $F_W(f-y)$ 换成 $F_W(f-y)+|f-y|/|f|$，(2) 中相应把 $F_W(h)$ 换成 $F_W(h)+|h|/|f|$。不用假设存在一个精确的全局比值极大窗。

## 共用法向时的大侧单根

回到[逐层分解 (1)](ladder.md#量词)的场对及同窗三次严格差。设 $\lambda_{j,Z}(f)\to1$，$F_W(f)=1$，在一枚共同的局部排名序下取 (1) 的 $v$，$\rho=\delta^{1/4}$。原窗另满足[原质量稿 (3)](density.md#近端法向的集中)的任一条件。$F_W(v)\le1$，$\lambda_{j,Z}(v)\to1$。因为 $(1-\rho)f\le v\le f$，在原质量尺度的紧性保留，若用从下趋一的剂量列，$J_Z(bv)/|v|\le J_Z(b f)/((1-\rho)|f|)$。故 $\alpha_{j,Z,v}$ 与 $v/|v|$ 的重叠趋零。由 (1) 同样适用于 $\alpha_{k,W,v}$，于是
$$
       \boxed{\qquad
          \eta_{W,v}(\{\lambda_{k,W}(v)\})/|v|\longrightarrow0 .
       \qquad}                                                      \tag{3}
$$
确实对两份概率 $\mu,\nu$ 有 $(\int\sqrt{d\mu\,d\nu})^2\le2\int\min(d\mu,d\nu)$，用密度较小和较大者的乘积作 Cauchy 即得。再用[任意排名 (3)](mask.md#任意排名与一次导数)完成。这条结论保留 $v/f\to1$ 的一致相对精度，只读指定的一枚大侧根，不要求与它以后的排名分离。若要在另一份删减窗上读全段，则可用[位置折扣 (5)](mask.md#保留近接触的删减)。

## 软化根的一个选择

在上述有原质量条件的近端列上取 $k=1$。另给任意 $\epsilon\downarrow0$。按 01 端[软化根 (5)][overlap]，$H_\epsilon(y)>F_W(y)$ 满足
$$
       J_W(y/H_\epsilon(y))=\frac{|y|}{\epsilon H_\epsilon(y)} .
$$
用 $H_\epsilon$ 代替上文的 $\lambda_{k,W}$ 作同一最小化，取
$$
          \delta'=\delta-\tfrac12\log(1-\epsilon),\quad
          \rho=(\delta')^{1/4}
$$
并使用罚项系数 $\sqrt{\delta'}$。则 $\lambda_{j,Z}\le F_W\le H_\epsilon\le F_W/\sqrt{1-\epsilon}$，初始亏量至多 $\delta'$。实轴严格单调给此读数的连续性，也可用固定试验首根前的连续性从定义式两侧夹逼。仍记最小点为 $v$，写
$$
   u=v/H_\epsilon(v),\quad
   A=DJ_W(u)[u]/J_W(u),\qquad
                \xi(w)=DJ_W(u)[w u]/DJ_W(u)[u].
$$
则
$$
       \boxed{\quad
         \|\xi-\alpha_{j,Z,v}\|_{\rm TV}=o(1),\qquad
           \epsilon A\longrightarrow\infty,\qquad
         \frac{H_\epsilon(v)}{F_W(v)}-1=o(\epsilon).
       \quad}                                                       \tag{4}
$$

确实令 $\pi$ 为 $u$ 的总质量归一磁谱。定义式给 $\int(1-\lambda^2)^{-1}\,d\pi=1/\epsilon$，故
$$
        A=2\epsilon\int(1-\lambda^2)^{-2}\,d\pi-1\ge2/\epsilon-1 .
$$
在最小点的下降方向，(2) 左端改成 $D_h\log H_\epsilon(v)$。按隐微分，
$$
    D_{wv}\log H_\epsilon(v)
                  =\frac{A\xi(w)-\int w\,dv/|v|}{A-1}.
$$
因此在 $0\le w\le1$ 上它和 $\xi(w)$ 相差 $O(\epsilon)$。还须控制例外集 $E$。对 $h=u\mathbf1_E$ 与 $u-h$ 用[双窗磁标 (2)][marker]，记矩阵 $T$、第一块投影 $P$、标向量 $m$，令 $w_*=(I-T)^{-1}m$。有
$$
   \xi(E)=\|Pw_*\|^2/\|w_*\|^2,\qquad
   \frac{\langle w_*,T w_*\rangle}{\|w_*\|^2}
                =1-\frac{1}{A}.
$$
给定 $0<s<1$，以 $(I+sP)^{-1/2}w_*$ 作 Rayleigh 商，得
$$
             (1+sF_W(h))
             \left(1-\frac{s}{1+s}\xi(E)\right)\ge1-1/A .
$$
所以 $\xi(E)\lesssim F_W(h)+1/A=o(1)$，固定 $s=1/2$ 即可。这里 $h$ 的 $F_W$ 上盖来自 $E$ 定义及 $v\le f$，并且 $H_\epsilon(v)\to1$。矩阵表示如先只对光滑窗使用，两部分作同一正磨光，保留二者之和及方向导数，再送极限即得同一不等式。结合 (2) 与两份概率总量相同，得 (4) 第一项。

此时 $\xi$ 与 $u/|u|$ 的重叠趋零。由[任意分区 Cauchy (4)](mask.md#任意排名与一次导数)，
$$
       (\epsilon A)^{-1}
          =\frac{J_W(u)^2}{|u|\,DJ_W(u)[u]}
          \le \left(\int\sqrt{d\xi\,d(u/|u|)}\right)^2=o(1).
$$
而 $A+1\le2/(1-F_W(u)^2)$，得 (4) 末项。此结论与软化根作为首根倒数**上盖**时的变分方向一致，不反向要求软化量有正的一阶下盖。这里没有把不同变分目标的最小点当作同一个窗。

[leaf]: ../../20261211-c4-01-dilation-order/polar/leaf.md
[sector]: ../../20261211-c4-01-dilation-order/rank/sector.md
[measure]: ../../20261211-c4-01-dilation-order/terminal/measure.md
[overlap]: ../../20261211-c4-01-dilation-order/walk/overlap.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md

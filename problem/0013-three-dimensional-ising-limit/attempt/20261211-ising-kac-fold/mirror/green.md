# 位置奇差的齐次能量对偶

采用[奇差极限](current.md)的全部输入，另用本端[两个一次标记的合并 (1)](../generator/far.md)、07 端[强入口 (2)][entry]与 03 的[质量矩 (1)–(3)][mass]。这是在任一实际切线上的候选推导。空间为水平面，面积二次范数记为 $\|f\|_2$，标记向量的范数不加下标。

## 结论

记 $C_i(f)=C_i(0,f)$，即[奇差稿 (1)–(3)](current.md)定义的负阶向量。若 $f$ 支在任一半径 $R$ 的圆盘内，则有统一 $\epsilon>0$ 满足
$$
 \begin{aligned}
  \|S_h C_i(f)\|&\le C\|f\|_2
      \begin{cases}
          \sqrt h\,g(h),&0<h\le R,\\
          \sqrt R\,g(R)(h/R)^{-1/2-\epsilon},&h\ge R ,
      \end{cases}\\
  \|K^{-1/2} C_i(f)\|^2
       =2\int_0^\infty\|S_h C_i(f)\|^2\,dh
                         \le C R^2 g(R)^2\|f\|_2^2.
 \end{aligned}                                                     \tag{1}
$$
上式同样适用于 $(1-\Pi)C_i(f)$ 和 $\Pi C_i(f)$。因而对每一 $v$ 在联合型域中，$f\mapsto\langle C_i(f),v\rangle$ 有一个面上局部二次密度 $T_i v$，
$$
                 \|T_i v\|_{L^2(B_R)}
                       \le C R g(R)\,\mathfrak h(v,v)^{1/2}.       \tag{2}
$$
比较[原始磁端的迹 (1)–(2)](../path/trace.md)，此处还承受了一阶位置奇差。不主张 (1) 的右边对所有 $f$ 可直接换成磁方差。

## 单位片和分档

先取 $R=g(1)=1$。按[奇差稿 (1)](current.md)，记 $A_d$ 为第 $d$ 档未加热的向量，
$$
         A_d(y)=2\int_{d\le|x-y|<2d}
                           (y_i-x_i) f(x)k(x,y)\,q(dx).
$$
有 $S_h C_i(f)=\sum S_h A_d$。从[单档 (4)](current.md)取 $t\downarrow0$，
$$
         \|S_h A_d\|\le C\sqrt h\,g(h)(d/h)^\eta\|f\|_2
                                          \qquad (d\le h).          \tag{3}
$$
远处另有
$$
                     \|A_d\|\le C d^{-1}\|f\|_2\quad (d\ge1).      \tag{4}
$$
有界多个初档用通常上盖即可。其余展开平方，对 $x,z$ 两个磁端和标记位置 $y$ 用[远端合并 (1)](../generator/far.md)中的核 $L$。两枚位置差至多 $C d^2$，$L\le C d^{-6}|x-z|g(|x-z|)^2$，对 $y$ 的面积至多 $C d^2$。$x,z$ 在同一固定圆盘，剩余卷积核局部可积，得 (4)。

## 正传递的另一估计

对任意固定 $p\ge2$ 和 $d\le h$ 有
$$
  \|S_h A_d\|\le C_p\|f\|_2
       \left[\max(1,d)\,\frac{g(h)}{\sqrt h}\right]^{1-1/p}
                        [\sqrt d\,g(d)]^{1/p}.                     \tag{5}
$$
取边长 $d$ 的网格及[方片参考](reference.md) $h_B$。设 $B^+$ 为将片向外各加宽 $3d$。有
$$
 \begin{gathered}
    |A_d(y)|\le P(y)U(y),\qquad
    P=\sum_B p_B h_B,\quad
    p_B=d\,g(d)\|f\|_{L^2(B^+)},\\
    U(y)=U_B\quad(y\in B),\qquad
                  \|U_B\|_{L^q(\pi)}\le C_q\quad(1\le q<\infty).
 \end{gathered}
$$
此处可把 $P$ 换成 $P_*=\sum_B p_B\mathbf1_B h_B$，这是后面乘 $U^p$ 所用的版本。证明在 $B$ 上换到 $H_B$ 参考。$k q/h_B(y)$ 相应换成 $k^B q^B$。$k^B$ 在该档有确定的统一上盖；以 $d$ 为单位，$q^B$ 是单位一次标记乘 $d\,g(d)$。磁窗 $|f(d\,\cdot)|$ 的面积二次范数为 $\|f\|_{L^2(B^+)}/d$。对其加权一次标记使用[单环 (2) 的近邻图积分](odd.md)，再乘位置差 $d$，即得所述 $U_B$，若 $p_B=0$ 可取零。因 $d M^B(B)$ 有一致二次矩，
$$
       \|P_* U^p\|^2\le C_p d^{-1}\sum_B p_B^2
                               \le C_p d\,g(d)^2\|f\|_2^2 .
$$

另一侧用 $S_h h_B=D P_h u_{H_B}$，其范数至多 $C g(h)/(\sqrt h\,g(d))$。这是[磁端总量 (1)][bridge]中总高度至少 $2h$ 的二点时间导数上盖，$H_B$ 总强度为 $1/g(d)$。由保正性和多片三角不等式，
$$
     \|S_h P_*\|\le \|S_h P\|
        \le C\,\frac{g(h)}{\sqrt h\,g(d)}\sum_B p_B
        \le C\max(1,d)\frac{g(h)}{\sqrt h}\|f\|_2 .
$$
末步用相交片数 $O(1+d^{-2})$ 和有界重叠。对任意非负单位向量 $v$，与 $S_h v$ 按 $P_*$ 加权作普通 Hölder，得
$$
  \langle S_h v,P_*U\rangle
        \le \langle v,S_h P_*\rangle^{1-1/p}
                   \langle v,S_h(P_*U^p)\rangle^{1/p}.
$$
取上确界，利用标记半群的二次压缩性得 (5)。这一步允许环境乘子无界，不假设它与热核独立。

## 取无穷高极限

令 $h\ge 1$，取 $1/2<\gamma<\alpha$。

* 在 $d>h^\gamma$ 上，(4) 的档和至多 $C h^{-\gamma}\|f\|_2$。
* 在 $1\le d\le h^\gamma$ 上，(5) 的档和至多 $C_p h^{-(1/2+\alpha-\gamma)(1-1/p)}\|f\|_2$，因 $\sqrt d\,g(d)$ 有界。固定充分大 $p$ 即有严格增益。
* 在 $d<1$ 上，对 (3) 用小的正权 $\vartheta$，对 (5) 用 $1-\vartheta$，取几何平均。所得 $d$ 幂至少为 $\eta\vartheta-(\beta-1/2)(1-\vartheta)/p$。先取充分小的固定 $\vartheta>0$，再取大 $p$，该数为正，且 $h$ 的衰减幂严格大于 $1/2$。

这就给 (1) 大高度一侧。小高度直接用[奇差 (2)](current.md)。按[谱带稿的尺度换元](band.md)，在 $R$ 单位下位置差和除以高度相消，$D$ 换出因子 $R^{-1/2}$，磁窗给 $g(R)$ 和面积二次范数的 $R$ 倍，恢复任意 $R$。原点谱原子为零由大时间衰减。谱积分的小时间段用 $\int_0^R h g(h)^2dh\le C R^2 g(R)^2$，大时间段用刚得的幂，即得 (1)–(2)。

[entry]: ../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[mass]: ../../20261211-ising-c4-03-even-channel/mass.md
[bridge]: ../../20261211-ising-c4-07-radial-comparison/shell/bridge.md

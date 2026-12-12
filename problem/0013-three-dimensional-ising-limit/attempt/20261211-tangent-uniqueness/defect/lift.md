# 固定格距的正源下确界给切线上的单向次序

采用[磁荷比极值](extremum.md)的 $m,n$ 两整数步长及方差单位 $u_t$。两层共同操作一个非负权表 $h_i$。第一层将每个 $h_i$ 按固定非零、非负、有限支撑模板平移到 $mi$ 附近，第二层按另一枚这样的模板平移到 $ni$ 附近。把各自生成的原格非负场记为 $A h,B h$。特别地可用[粗站和细胞](cell.md)以及单站对单站。对原格磁荷记
$$
             \rho_+=\inf_{h\ge0,\ h\ne0}
                         \frac{L(Ah)}{L(Bh)},
$$
其中 $h$ 只读有限点。若沿 $R\to\infty$ 有
$$
       X_{mR}\Rightarrow X,\qquad X_{nR}\Rightarrow Y,\qquad
                   u_{nR}/u_{mR}\to a\in(0,\infty),
$$
则在 $\rho_+>0$ 时
$$
  \boxed{\quad L_X(a\rho_+ f)\ge a\rho_+ L_Y(f)
                         \quad(f\ge0\text{ 光滑紧支}).\quad}        \tag{1}
$$
特别地 $a\rho_+\le c_*(X,Y)$，右边为[切线次序稿](order.md)的硬钉最小比。这里同样不假设两枚切线已有尺度律。定义中的正场可任意小，故 $\rho_+<\infty$。对所列两类实例，其正性由[格胞稿 (2)–(3)](cell.md)给出。

## 直接复制固定的近极值源

固定一份 $h$，记 $p=L(Ah),q=L(Bh)$，均严格正。把一个含 $f$ 支撑的有理立方均分为 $N^3$ 块，$N^3 q/u_{nR}\to M$，$M$ 为充分大固定常数。按[硬钉替换 (7)](../../20261211-ising-kac-fold/extremal/capacity.md)选部分中心，使
$$
           \frac{q}{u_{nR}}\sum_i \delta_{x_i}\Longrightarrow f(x)\,dx .
$$
各中心可以落到最近的共同指标格 $R^{-1}\mathbb Z^3$。将 $h$ 的一份副本平移到每个入选中心的整数指标，合并为 $h_R$。由于 $N=O_{m,n,h}(R^{b/3})$，格上副本相距趋于无穷。值得注意的是掌握两层的原格模板后，每一份副本的荷恰为 $p,q$，不依赖 $R$。

在各块内取同心且边长占比为 $\eta$ 的均匀小立方，第一层施加总量 $(1+\varepsilon)p$ 的原格软场，第二层施加 $(1-\varepsilon)q$。记两份均匀软场为 $H_R^X,H_R^Y$。在每层的中间分隔面上，[有号相对投影 (1)](../../20261211-ising-kac-fold/extremal/order.md)对固定副本的归一权减一给相对误差 $o_R(1)$，因为支撑与磁荷均固定，分隔距离 $\asymp R/N\to\infty$。对均匀软场，按[硬钉替换 (4)–(5)](../../20261211-ising-kac-fold/extremal/capacity.md)用归一权减一，误差至多 $C\eta^\gamma+o_R(1)$。确实此时原格总量固定，均匀小立方边长趋于无穷，所以线性磁窗二阶范数趋零。于是先固定充分小的 $\eta$，取 $\varepsilon=C'\eta^\gamma$，再取充分大的 $R$，可逐个副本作有序替换。保留其它副本在外部的非负实场，便有
$$
       L(H_R^X)\ \ge\ L(A h_R)\ \ge\ \rho_+ L(B h_R)
                                      \ \ge\ \rho_+ L(H_R^Y) .
$$
给出 (1) 的是中间这一步使用**固定格距下所有实际源的下确界**，无须比较使用了不同模板的单份小块。

整体除以 $u_{mR}$。固定 $\eta$ 时，两份均匀软源在各自的场单位下均有一致有界密度，分别弱收敛到 $(1+\varepsilon)a(p/q) f$ 与 $(1-\varepsilon) f$。按[切线次序稿](order.md)中的二点包络和[远端传递](../transport/charge.md)，磁荷也收敛。令 $\eta\downarrow0$，得
$$
                 L_X(a(p/q) f)\ge a\rho_+ L_Y(f).
$$
取固定有限源的序列使 $p/q\downarrow\rho_+$ 即得 (1)。让测试趋向同一个正硬钉图样便有 $a\rho_+\le c_*(X,Y)$。

## 能够恢复两种方向的情形

若正反两个模板次序的下确界分别为 $\rho_+,\rho_-$，则
$$
        \rho_+\rho_-\le c_*(X,Y)c_*(Y,X)\le1 .
$$
尤其若两端最小比的乘积为一，则全部同尺寸硬钉表成比例，由[硬钉识别](../../20261211-ising-kac-fold/extremal/capacity.md)及方差规范推出同律。这一乘积不因两单向下界均为正就自动为一。与[任意递增读数的极值](extremum.md)相比，本页只使用正源，不具备在极值点将任意光滑奇函数作双向扰动的自由度。

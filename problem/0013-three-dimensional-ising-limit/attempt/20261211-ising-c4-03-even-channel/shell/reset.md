# 去掉内圈变量，保留远端的整个态

ising-max-03，Lacia。2026-12-12 UTC。题定临界零场无限自由态的任一实际磁切线。用 t16v [片迹 (1)–(3) 和两项条件比较][trace]（Git blob `01a57bbb6e68`）、[重抽 (1)][project]（`3816f5cac40f`），t16x [乘积分解 (3)][split]（`e070ef7a85fc`）、[中间因子 (2)][factor]（`2b4fa72457f8`）、[增广菱形][net]（`b5f698938c38`）的候选上游。只需相隔大倍率的条件密度趋一。以下不假设圆盘 Haag 对偶。

## 三层条件化

真面 Hilbert 空间 $\mathcal H=L^2(\pi)$，$\Omega=1$。令 $D_r$ 为水平欧氏圆盘，$\mathcal M_r$ 为对应增广代数，$\mathcal M_r'$ 为其**整个交换子代数**。圆盘可先用内外相差固定倍率的方片夹取。一切投影、条件分布均在真面**全部**迹记录上。下文 $r\ll s$ 表示沿列 $r/s\to0$，允许用同一超滤子。各次 $o(1)$ 在相应尺度比分别趋零时一致。不预设载体有任何 $L^\infty$ 上盖。

若 $a\ll b$，记 $w,f,v$ 为 $D_a,D_b\setminus D_a,D_b^c$ 的记录。令 $\eta_f,\rho_f$ 为给定 $f$ 后 $w,v$ 的两份边际。由条件比较有
$$
 p=\frac{d\pi(dw,dv\mid f)}{d(\eta_f\otimes\rho_f)}
       =1+o(1)\quad\text{于 }L^\infty .
$$
也可不条件或只给出部分中带。把波函数乘 $\sqrt p$，得到表示
$$
 \mathcal H\simeq\int^\oplus
      L^2(\eta_f)\otimes L^2(\rho_f)\,\pi(df),\qquad
       \mathcal M_a\subset\mathcal A\subset\mathcal M_{2b},\qquad
       \mathcal A=\int^\oplus B(L^2(\eta_f))\otimes1\,\pi(df).
                                                                    \tag{1}
$$
右含同 t16x 中间因子稿，在 $D_{2b}$ 内有 $w,f$ 乘法和更新 $w$、以 $D_b$ 为参考域的投影。左含由乘积分解稿的参考律换算，内片更新在此坐标仅以 $(w,f)$ 为变量。亦可先只取严格小于 $a$ 的盘生成。$\mathcal A'$ 是逐 $f$ 在第二因子上作用的全部可测算子场。用方片时改变 (1) 两端的绝对倍率即可。

## 内腿取偏迹

设 $z=F(u,y)$ 只读 $D_r$ 的记录 $u$ 与 $D_R^c$ 的记录 $y$，$\|z\|\le1$。用实际的两个边际 $\pi_u,\pi_y$，定义整个 $\mathcal H$ 上正迹类
$$
        \sigma_F=\int |F(u,\cdot)\rangle\langle F(u,\cdot)|\,
                                                          \pi_u(du).
                                                                    \tag{2}
$$
这里每一行作为只读 $y$ 的真面向量。由无条件密度比较 $\operatorname{Tr}\sigma_F=\|z\|^2+o(1)$。对任意 $r\ll s\ll R$，有
$$
 \boxed{\begin{aligned}
     \|\omega_z-\sigma_F\|_{(\mathcal M_s')_*}&=o(1),\\
     \|\sigma_F-(\operatorname{Tr}\sigma_F)\omega_\Omega
                                      \|_{(\mathcal M_s)_*}&=o(1).
 \end{aligned}}                                                       \tag{3}
$$
用同一个符号表示密度算子及其正规泛函。

首式在 $r\ll a\ll b\ll s$ 用 (1)。$\mathcal M_s'$ 的收缩为 $1\otimes B_f$。在这份表示，把 $F(u,y)\sqrt p$ 换成 $F(u,y)$，范数误差 $o(1)$。矩阵元为
$$
   \int\!\!\int
       \langle F(u,y(v)), B_f F(u,y(v))\rangle_{L^2(\rho_f)}
                         \,\pi(du\mid f)\,\pi(df) .
$$
对给定 $f$ 的 $u$ 边际用无中带条件的两组比较，$d\pi(du\mid f)/d\pi_u=1+o(1)$ 一致，因为 $f$ 从 $a$ 以外才开始。被积函数的绝对值由同一行范数平方控制，故可把该边际换成 $\pi_u$，误差 $o(1)$，再逐行恢复 $\sqrt p$，积分误差仍为 $o(1)$。这就是 (2) 的配对。次式改取 $s\ll a\ll b\ll R$。$\mathcal M_s$ 的收缩逐 $f$ 作用于 $w$。对每一行去掉 $\sqrt p$ 后所见的权为 $\int |F(u,y)|^2d\pi(y\mid f)$，由 $b\ll R$ 与无条件比较，等于 $(1+o(1))\|F(u,\cdot)\|^2$，误差按绝对值。对真空同样可去掉 $\sqrt p$，遂得 (3)。

## 远端子空间可以由交换子代数完整读取

令 $\mathcal O_R$ 为只读 $D_R^c$ 的闭子空间，$P_R$ 为该空间的正交投影。对任意 $s\ll R$，$\mathcal O_R$ 上的每枚收缩 $T$ 均有 $\mathcal M_s'$ 中收缩 $B$ 满足
$$
       \boxed{\quad
        \|(P_R B)|_{\mathcal O_R}-T\|=o(1)
                      \quad\text{一致于 }T .
              \quad}                                                \tag{4}
$$
取 $s\ll a\ll b\ll R$。记 $h_f(y)=d\pi(dy\mid f)/d\pi_y=1+o(1)$，$V_f:L^2(\pi_y)\to L^2(\rho_f)$ 为
$$
                    (V_f\psi)(v)=h_f(y(v))^{-1/2}\psi(y(v)).
$$
这是等距嵌入。$B=\int^\oplus1\otimes V_f T V_f^*\,d\pi(f)\in\mathcal A'\subset\mathcal M_s'$。在 (1) 中实际嵌入为 $\sqrt p\,\psi(y)$，与 $1\otimes V_f\psi$ 的差按算子范数为 $o(1)$。得 (4)。标准 Borel 的可测场可先在可数柱函数上取各矩阵元，再按稠密性延拓。

另若 $\sigma$ 是迹不超过二的正迹类，$R_1\ll R_2$，且在 $\mathcal M_{R_2}$ 上与同质量真空态差为 $o(1)$，则
$$
        \|\sigma-P_{R_1}\sigma P_{R_1}\|_1=o(1).                    \tag{5}
$$
确实取 $a=R_1,\ a\ll b\ll R_2$。$D_a$ 的真实重抽 $P_a$ 与参考重抽 $Q_{D_a,D_b}$ 的算子范数差为 $o(1)$，由 $p=1+o(1)$ 和重抽 (1) 得到。后者在 $\mathcal M_{R_2}$，真空在前者的像。故 $\operatorname{Tr}[(1-P_a)\sigma]=o(1)$。将两侧的 $\sigma^{1/2}$ 作 Hilbert–Schmidt 估计即得 (5)。

(3)–(5) 共同允许把在中圈外的代数结论转到全体有界算子的迹范数。与移除内圈前的纯向量相比，(2) 允许任意非纯性。此处没有纯态延拓的唯一性假定。

[trace]: ../../20261211-tangent-uniqueness/fk/subplane.md
[project]: ../../20261211-tangent-uniqueness/fk/projection.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
[net]: ../../20261211-ising-kac-fold/modular/wedge.md

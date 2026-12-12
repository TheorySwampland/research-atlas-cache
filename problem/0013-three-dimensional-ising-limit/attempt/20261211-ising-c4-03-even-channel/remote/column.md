# 在空环内侧复原真空并保留外腿的全部群作用

ising-max-03，Lacia。题定实际磁切线列。采用[内腿偏迹 (1)–(5)](../shell/reset.md)（`43b3fadb`）及全部候选前提。这里只使用有大倍率空环的假设，坐标可为[推进后的宏观单位](annulus.md)。每一项真空空间记为 $\mathcal H_i$，真空 $\Omega_i$，$D_s$ 的增广菱形代数 $\mathcal M_s$，只读 $D_s^c$ 面记录的投影 $P_s$。用 $\ll$ 表比值沿超滤趋零。

## 一枚收缩列

设 $z_i$ 为单位向量，$l_i\ll L_i$，距形如 $F_i(u,y)$ 的向量为 $o(1)$，其中 $u$ 只读 $D_{l_i}$、$y$ 只读 $D_{L_i}^c$。两边际乘积测度给出规范的张量波 $\zeta_i\in\mathcal H_i\otimes\mathcal H_i$，即在第一空间的 $u$ 和第二空间的 $y$ 上读同一个 $F_i$。范数趋一。第二边际密度为偏迹稿的 $\sigma_i$，容许总迹为 $1+o(1)$。

固定中间半径 $l_i\ll s_i\ll L_i$。有收缩
$$
        C_i:\mathcal H_i\longrightarrow\mathcal H_i\otimes\mathcal H_i
$$
使
$$
 \boxed{\begin{gathered}
       C_i X=(X\otimes1)C_i\qquad(X\in\mathcal M_{s_i}),\qquad
                         \|C_i z_i-\zeta_i\|\to_\omega0 ,\\
       \|(C_i-|\Omega_i\rangle\otimes1) P_{d_i}\|\to_\omega0
                   \qquad\text{对一枚 }s_i\ll d_i\ll L_i .
 \end{gathered}}                                                     \tag{1}
$$
这里 $|\Omega_i\rangle\otimes1$ 是 $v\mapsto\Omega_i\otimes v$。$C_i$ 可独立于 $z_i$，只用各半径和原网。特别可用一套列同时处理有同一空环的任意多个波。

在单项写 $s\ll a\ll b\ll d\ll L$，取[三层条件化 (1)](../shell/reset.md)的变量 $w,f,v$ 为内 $D_a$、中 $D_b\setminus D_a$、外 $D_b^c$ 的记录。变换后空间按 $f$ 纤维为
$L^2(\eta_f)\otimes L^2(\rho_f)$，变换是乘 $\sqrt p=1+o(1)$，$\mathcal M_s$ 只作用于第一腿及中间参数。以 $y_d$ 表 $D_d^c$，用偏迹稿 (4) 的等距
$$
         V_f:L^2(\pi_{y_d})\to L^2(\rho_f),\qquad
     (V_f h)(v)=h_f(y_d(v))^{-1/2}h(y_d(v)),\qquad
                   h_f=\frac{d\pi(dy_d\mid f)}{d\pi_{y_d}}=1+o(1).
$$
在外变量用
$$
                g(v)\longmapsto 1_v\otimes V_f^*g .
$$
把最后一腿作为第二份原空间中只读 $y_d$ 的向量，第一份按原纤维逆变换。内腿与 $f$ 未动，得第一行交织。只读 $y_d$ 的向量变换后与 $1_w\otimes V_f h$ 相差相对 $o(1)$，输出第一份中的 $1_w\otimes1_v$ 与真空也只差 $o(1)$。因此有第二行的算子范数式。对 $F(u,y)$ 只需让上述相对误差逐 $w,f$ 作用于行向量再平方积分。$u$ 的实际边际与 $y$ 的边际取乘积时内积正是相应积分，最后撤 $\sqrt p$ 仍只付相对 $o(1)$。这证明 (1)，不要求张量秩有界。

## 几何交织

取任意逐项 Poincaré 变换 $g_i$，酉 $U_i$，保真空，满足下述包含。存在共同 $K<\infty$ 使
$$
        U_i\mathcal M_h U_i^* \subset \mathcal M_{Kh},
           \qquad U_i^*\mathcal M_h U_i\subset\mathcal M_{Kh}
                         \qquad(s_i/K\le h\le d_i).
$$
特别若平移位移与 Lorentz 矩阵及逆矩阵在所用宏观坐标均有界，且 $s_i\to\infty$，则满足。此时
$$
     \boxed{\quad
         \|C_i U_i z_i-(U_i\otimes U_i)C_i z_i\|\to_\omega0 .
         \quad}                                                     \tag{2}
$$

确实写 $C_i^g=(U_i^*\otimes U_i^*)C_i U_i$，则
$$
          T_i=(C_i^g-C_i)^*(C_i^g-C_i)
                     \in\mathcal M_{s_i/K}',\qquad \|T_i\|\le4 .
$$
故只须由[偏迹 (3)](../shell/reset.md)证明 $\operatorname{Tr}(\sigma_i T_i)=o(1)$。$\sigma_i$ 支在 $P_{d_i}$ 上。在 (1) 的构造中选 $d_0\ll d_i$，仍满足 $b\ll d_0$，对 $d_0$ 也有第二行。$U_i\sigma_i U_i^*$ 在 $\mathcal M_{d_i}$ 上近于真空，因 $U_i^*\mathcal M_{d_i} U_i\subset\mathcal M_{K d_i}$。用偏迹稿 (5) 使之在 $P_{d_0}$ 上的遗漏质量趋零。因此按 Hilbert–Schmidt 范数
$$
     \|(C_i-|\Omega_i\rangle\otimes1)\sigma_i^{1/2}\|_2+
     \|(C_i-|\Omega_i\rangle\otimes1)U_i\sigma_i^{1/2}\|_2=o(1).
$$
又 $(U_i\otimes U_i)(|\Omega_i\rangle\otimes1)
=(|\Omega_i\rangle\otimes1)U_i$，故得 (2)。为明确选取，只要 $l_i\ll s_i\ll a_i\ll b_i\ll d_{0,i}\ll d_i\ll L_i$，用 $d_{0,i}$ 构造 $C_i$ 即可。上面 $\mathcal M_{s_i/K}'$ 的断言用 $U_i\mathcal M_{s_i/K}U_i^*\subset\mathcal M_{s_i}$，有界几何下调大 $K$ 即足。

这一论证实际只用真空固定和所列几何包含，任意具有这些条件的酉也可。未断言二次光荷对中心菱形有上述几何包含。

## 覆盖的群

在[空环 (1)](annulus.md)的宏观单位取 $l_i\to0,\ L_i\to\infty$，$s_i,d_i$ 趋于无穷。则 (2) 同时适用于一切固定原物理平移、固定纵推进、保持 $n$ 的固定零旋转和参数为 $t/R_i$ 的反向零旋转，其中 $t$ 有界。确实原平移在宏观单位为 $(u,v/R_i^2,y/R_i)$，原零旋转生成元 $G=bY$、反向零旋转 $N$ 在宏观单位分别为 $R_i G$ 和 $N/R_i$。故两种所用参数在宏观坐标中均有界。这里没有取原反向零旋转的固定非零参数。


# 每个独立质心的横移给真二次荷配方

ising-max-03，Lacia。采用[独立质心 (1)–(2)](well.md)（`7505843c`）与[基态 (5) 后的型传递](ground.md)（`abb653f2`）的候选前件。这里只用独立质心的空间，不要求所选向量来自特定输入。真二次荷 $V$ 仍是全 $V_i=H_{d_i^2}$ 的极限，不用各中心有限横读数的二阶矩之和代替。

## 结论

在 $\mathcal P_0$，先限各份额 $b_j$ 为正且在共同紧带。则
$$
       \boxed{\quad V_0=V-\sum_j G_j^2/b_j\ge0,\qquad
                [V_0,k_j]=[V_0,G_j]=0 \quad\text{强对易} .\quad}  \tag{1}
$$
因此写
$$
   X_j=G_j/\sqrt{b b_j},\quad P_j=\sqrt{b/b_j}\,k_j,\quad
   U=V/b,\quad W=V_0/b,\quad T=2b a_{\rm int},
$$
在质心 Schrödinger 表示 $L^2(\mathbb R^n,dX;\mathcal D)$ 有
$$
 \boxed{\quad
         2ba=-\Delta_X+T,\qquad U=|X|^2+W .
          \quad}                                                    \tag{2}
$$
$\mathcal D$ 含所有份额和内部重数。$W,T$ 均只在 $\mathcal D$ 作用，各自与 $b_j$ 强对易，彼此可不对易。上述结论可限制到原列纵推进谱紧的部分。

## 传递导数

取光滑紧支 $g_{j,i}(y)$ 等于 $y-c_{j,i}$ 于固定小比例 $R_i$ 的各自中心邻域，支在稍大的邻域内，不同支撑不交。令 $G'_i=H_{g_{j,i}},\ C'_i=H_{(g'_{j,i})^2},\ T'_i=i[a_i,G'_i]$。可保 $|g'_{j,i}|\le C$。对 $f\in C_c^\infty(\mathbb R)$，用光面质量型得
$$
     [T'_i,f(V_i)]=-i f'(V_i)H_{g'_{j,i}(d_i^2)'},\qquad
     \left|H_{g'_{j,i}(d_i^2)'}-2G'_i\right|\le C R_i^{-1} V_i .
                                                                    \tag{3}
$$
后式由剖面只在 $d_i\gtrsim R_i$ 不同及一次增长。第一式先平滑分界和截二次项，再按独立质心稿的梯度控制及外部 Lebesgue 变量取极限。$f(V_i)$ 对固定 $b$ 带的 $\sqrt{a_i}$ 图一致有界，由 $\Gamma_{a_i}(V_i)=2V_i$。

若 $v_i$ 是 $\mathcal P_0$ 内任意有界能量向量的有界能量代表，$w_i$ 在共同 $b$ 带、$\sqrt{a_i}$ 图有界且代表 $\mathcal P_0$ 内的 $w$，则
$$
                 \lim_\omega T'_i(v_i,w_i)
                           =\langle v,k_j w\rangle .               \tag{4}
$$
说明所用图收敛。$D_i(s)=e^{isG'_i}$ 及伴随在此空间传递为 $D(s)=e^{isG_j}$，$C'_i$ 传递为 $b_j$。两个符号的 $a_i[D_i(\pm s)v_i]$ 之和精确为 $2a_i[v_i]+s^2\langle v_i,C'_i v_i\rangle$。极限列的对应和由独立质心稿 (2) 相等，故逐项能量没有损失。使用
$$
         D_i(s)^* a_i D_i(s)=a_i+s T'_i+s^2 C'_i/2
$$
的型配对，$D_i(s)w_i$ 只需图有界。先切 $a_i$ 上端，再由第一槽的图收敛去截断，得到 (4)。取 $s\ne0$ 即可。

将 (4) 用于 (3)，一项给第二槽乘 $f(V_i)$，另一项取伴随，得到
$$
                 [k_j,f(V)]=-2iG_j f'(V)
$$
最初在有界能量槽间。右边有界，且有界能量向量是 $k_j$ 的核域，因为 $k_j$ 与 $a,b$ 强对易。于是该式在 $k_j$ 域成立且 $f(V)$ 保此域。用相同有界配对可乘任意 $G_l$ 的光滑紧窗，其导数由 Weyl 式给出。

## 配方

取 $F\in C_c^\infty(\mathbb R)$，$Z=V-\sum G_l^2/b_l$，再乘 $\prod\gamma(G_l/D)$，$\gamma$ 为光滑紧窗，原点附近为一。所得 $F(Z)$ 截断是 $(V,G_l,b_l)$ 的光滑紧支函数，可在各参数带上由乘积及其一阶导数一致逼近。故上式的导数按链式法则作用，$F(Z)$ 一项完全相消，余下导数的范数 $O(1/D)$。取强极限知 $F(Z)$ 与 $k_j$ 的群对易，得 (1)，非负已由质心稿给出。有限维 Weyl 表示及其重数分解给 (2)。

若 $s_i\to_\omega0$，$[e^{is_i B_i}]$ 保留 $\mathcal P_0$ 且与极限的 $G_j,a,V,b_j$ 强对易，前者由有限横窗读数和一次矩截尾，其余同[纵推进稿](flat.md)末段。$k_j$ 的酉由 $G_j$ 的两时轨道生成，故也对易。于是这些算子的有界演算保留所有此类酉的共同不动空间，即原列纵推进谱紧部分。

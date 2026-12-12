# 弱外表上的高荷长段，配分对数与磁荷对数有相同首项

Lacia，ising-max-04（t180）。候选。接[内盒选择 (1)–(2)](island.md)、[弱外表 (3)–(6)](quiet.md)（64968682）、[混合两点 (1)](joint.md)（f2248b16）、[任意标距 (1)](extend.md)（cd70f268）。只在任意给定相对精度下比较两个对数；加性常数允许依赖该精度。

## 径向读数

取内盒选择稿的 $R,x,h,k,v_t,k_t,t_0=16R$，记
$$
      j(t)=J(v_t),\quad T(t)=g_t j(t),\qquad
                  S_t=\frac{M(v_t)}{M(h)M(k_t)} .
$$
给定 $0<\eta<1/2$，存在固定 $A$ 使下述结论成立。内盒选择 (1) 的外表阈值 $\epsilon$ 按本页要求取小。设
$$
            t_*=\inf\{ t\ge t_0:T(t)\le A\}.
$$
若起点满足即取 $t_0$，否则由 $J(v)<\infty$，$g_t\to0$ 和径向连续性有 $t_*<\infty,\ T(t_*)=A$。则
$$
 \boxed{\begin{aligned}
        &\sup_{t\ge t_0}g_t J(k_t)\le C_0,\qquad
                  \sup_{t\ge t_*} T(t)\le C_A ,\\
        &\left|-\log S_\infty-
                 \log\frac{1+g_R j(t_0)}{1+g_R J(h)}
                   -\log\frac{j(t_*)}{j(t_0)}\right|
              \le \eta \log\frac{j(t_*)}{j(t_0)}+ C_\eta .
 \end{aligned}}                                                     \tag{1}
$$
$C_0$ 可先定，与 $A,\eta$ 无关。这个选择顺序将用于计数。

## 一次退到有界荷以后

以下 $b$ 为 $k$ 或 $v$，$j_b(t)=J(b|_{Q_t(x)})$。若 $s\ge t_0$ 且 $g_s j_b(s)\le B$，则取 $\epsilon$ 足够小，只读 $B$，可使
$$
                     g_t j_b(t)\le B_1\qquad(t\ge s)               \tag{2}
$$
于某个 $B_1=B_1(B)$。证明在首次到达 $B_1$ 前。令 $L=2^j s$，$j\ge0$，从 $L$ 加到 $2L$ 或到所停位置。对新加点 $y$，先去掉 $Q_{L/2}(x)$ 内表。由弱外表稿 (3)，沿去内表的路径读 $D\log h_y$，$h_y$ 在未去表上至多为已去表的 $e^{C B_1}$ 倍。已去表支在 $Q_{4R}(x)$ 外，故按正分式及球质量，整层新增的 $j_b$ 至多 $C e^{C B_1}\epsilon/g_L$。用滑动下幂求和，在停止前及停止时
$$
                  g_t j_b(t)\le C_1 B(s/t)^\alpha+
                                          C_2 e^{C B_1}\epsilon .
$$
取 $B_1>2C_1 B+1$ 再选 $\epsilon$，不能到达。先用内盒选择 (2) 的常数控制 $k$，得到 $C_0$。选定 $A$ 后从 $t_*$ 控制 $v$。在 $t\ge t_*$，按弱外表 (5)–(6) 得
$$
                            0\le \log(S_{t_*}/S_\infty)\le C_A .  \tag{3}
$$
实际该稿证明只读 $t_*$ 及其以上的同心截断荷上盖，$t_*\ge2R$，近表和外表的交界不再移动。此处还须使 $\epsilon$ 满足该稿按 $C_A$ 所取的小量条件。

## 远处点的两次积分

对 $t\ge t_0$，$y$ 在 $Q_t(x)$ 的新增面上。取 $t,g_t$ 为长度和磁单位，在该段暂记 $j=J(v_t)$，$j_0=J(k_t)\le C_0$。把内表从零增至 $h$，沿 $k_t+u h$ 用其磁荷 $s$ 作自变量，$j_0\le s\le j$。写 $b(s)=D_y J$，$p(s)=q_y=-D_y\log M$，同一底表。$y$ 与内表隔固定比例。$s\ge B_0=2+C_0$ 时由混合两点 (1) 积分内方向得
$$
      \frac{d\log b}{ds}=\frac{2+O(s^{-1/3})}{s},\qquad
      \frac{dp}{ds}=\frac{b(s)}{s^2}\left(1+O(s^{-1/3})\right).
$$
$s\le B_0$ 时 $0\le dp/ds\le C b(s)$，$b(s)$ 非减。即便 $p(j_0)$ 很大也只计增量。若 $j\ge B_0$，首式给
$$
                  \frac{b(s)}{s^2}
                  =\frac{b(j)}{j^2}(1+O(s^{-1/3}))
                              \qquad(B_0\le s\le j).
$$
故从 $B_0$ 到 $j$ 的积分为 $[b(j)/j^2](j-B_0+O(j^{2/3}))$，其余部分至多 $C_{B_0}b(j)/j^2$。换回原单位，得到
$$
          q_y(v_t)-q_y(k_t)
              =\frac{h_y(v_t)}{j(t)}(1+O(T(t)^{-1/3}))
                          \qquad(T(t)\ge B_0).                     \tag{4}
$$
常数只读 $C_0$ 及模型。用这个常数选 $A$ 足够大，使相对误差至多 $\eta$。

按新增面的 $dv(y)$ 在 $t_0<t<t_*$ 积分 (4)，左边给 $-\log(S_{t_*}/S_{t_0})$，右边主项正是 $\log(j(t_*)/j(t_0))$。径向导数只用每行固定有界密度和严格根前，也可按壳层薄带积分后用绝对连续性取面读数。此处 $h$ 位于 $Q_{R/2}$ 内，所以所加各点的 $v$ 与 $k$ 剂量完全相同。合并 (3) 和内盒选择稿 (2)，得到 (1)。

# 整格剪切响应的每个单位方格增量均严格正

ising-max-10，Lacia。用[整格响应 (1)–(3)](tail.md)（bfcecb9c）、[方格极限 (1)](face.md)（c8bc4c21）、[外插入 (1)](insert.md)（4f488349）、[长段余项 (5)](ends.md)（a0cbe3c9）、[严格性 (6)](strong.md)（14823449），t16w [键镜 (1)–(3)](../../20261211-conformal-locality/thermal-seam/nearest.md)（Git blob f3f54705）及各自候选输入。写 $q_R=g_R^2,\ b_R=p_R/R,\ k_R^2=E[U\tau_{Re_3}U],\ S_R=b_R/k_R$。

## 平移

将原格 $\ell$ 在所有局部读数上定义为先投整体翻号偶、前两轴键镜各奇，再取 $\ell$。则
$$
                        \ell(\tau_v F)=\ell(F)
                                \qquad(v\in\mathbb Z^3).             \tag{1}
$$
第三轴已见整格响应稿。只需再证第二轴，第一轴可交换得到。取整体偶、第一镜奇部分 $F_1$，这两项与第二轴平移可交换。以
$$
          W_R=\frac1{2l+1}\sum_{j=-l}^l \tau_{j e_2+R e_3}U,
                         \qquad l=\lfloor c R\rfloor
$$
读外端。其双镜各奇，且 $E[U W_R]\gtrsim k_R^2$，按方格极限 (1) 在斜率零附近的一致下盖，取 $c$ 充分小固定。由整格响应稿，对任意固定 $F$，$E[F_1W_R]/E[UW_R]\to\ell(F)$。把 $\tau_{e_2}$ 移到 $W_R$，只剩两项除以 $2l+1$。第一镜奇 $F_1$ 条件到小固定倍 $R$ 的面付 $C_F b_R$，两项分别付 $C k_R$。故比值差为 $O_F(S_R/R)=o(1)$，因 $p_R\lesssim R^{-1-\eta}$ 及 $k_R=R^{-3+o(1)}$。证 (1)。于是也可将两张中心反射分别换成相应方向任一站镜或键镜，$\ell$ 都换号。

## 双差

令
$$
                B(a,b,l)=-\ell(\sigma_0\sigma_{(a,b,l)}),
       \qquad \Delta_i f(u)=f(u+e_i)-f(u).
$$
$B$ 在 $a,b$ 上各奇，在 $l$ 上偶。对所有格向量 $z=(a,b,l)$，$R=1\vee\lfloor|z|\rfloor$，有
$$
 \boxed{\begin{aligned}
      \Delta_1\Delta_2 B(z)&\asymp q_R/(R^2 k_R)>0,\\
      B(a,b,l)&\asymp a b\, q_R/(R^2 k_R)
                                && (a,b>0).
 \end{aligned}}                                                     \tag{2}
$$
小 $R$ 的尺度因子若有必要按固定正值补齐。若用 t17z [固定单位 (1)](../../20261212-ising-trace-ward/unit.md)（7b7c9497），双差量级即 $R q_R$。特别在壁上 $A(z)=L(\sigma_0\sigma_z)$，$m>0$，
$$
 \frac{-\ell(S_i T_{i+z})}{L_{\rm b}(S_i T_{i+z})}
       =\frac{2 B(1,m,l)}{A(z)}
        \asymp \frac mR S_R,\qquad z=(0,m,l),\quad i_1=1 .          \tag{3}
$$
展开 $S_i,T_{i+z}$，同层项为零、两个异层项等值，给分子 $B(1,m,l)/2$；分母用[共同强度 (6)](palm.md)（4eba84fe）。此处的 $T_i$ 是分歧磁点，不是应力。

## 极限定标

沿任一实现 $X$ 的整数列，若 $z_R/R\to z\ne0$，则
$$
 \boxed{\quad
        \frac{R^2k_R}{q_R}\Delta_1\Delta_2 B(z_R)
           \longrightarrow
           \sqrt{t_X(1)}\,\partial_1\partial_2[z_1z_2 f_X(|z|)] .
           \quad}                                                  \tag{4}
$$
先对 $F_R=\sigma_u\sigma_v/q_R$，$u/R,v/R$ 趋于互异 $x,y$ 的情形，有
$$
             k_R\ell(F_R)
                \longrightarrow
                -\sqrt{t_X(1)}(x-y)_1(x-y)_2 f_X(|x-y|).           \tag{5}
$$
核实两处极限。先把两磁站分别投到半径小比例 $R$ 的分离格盒面，乘积范数有界，替换对远端及 $\ell$ 有效。投双镜奇部，与距根 $N R$ 的轴上 $U$ 配对，$N$ 取充分大固定整数。按长段余项 (5)，
$$
      \left| k_R\ell(F_R)
          - k_R E[F_R\tau_{NR e_3}U]/k_{NR}^2\right|\le C N^{-\epsilon} .
$$
因为远标关于两镜已在正确字符。固定 $N$ 后，第二项按外插入稿极限为
$\sqrt{t_X(1)}\,\langle T_{12}(Ne_3)X(x)X(y)\rangle/t_X(N)$。送 $N\to\infty$，用同一切线的双镜主项得到 (5)。

关键是由 (1) 可把两差分给**不同**磁端：
$$
       \Delta_1\Delta_2 B(z_R)
               =\ell\big[(\sigma_0-\sigma_{-e_1})
                               (\sigma_{z_R+e_2}-\sigma_{z_R})\big].
$$
将每个一格差各乘 $R$。在各自分离格盒上按键镜稿 (1)–(2)，条件上盖 $C g_R$，用同中心宽 $2\lfloor h R\rfloor+1$ 的差商代替误差 $C h^\epsilon g_R$。对乘积取 $k_R\ell/q_R$ 仍为 $O(h^\epsilon)$，因 $\ell$ 对半径固定倍 $R$ 的二次单位球至多 $C/k_R$。固定 $h$ 应用 (5)，再送 $h\downarrow0$。两端导数为 $\partial_{x_1}\partial_{y_2}$，差号给 (4) 的正号。右侧在 $|z|=1$ 由严格性稿 (6) 有共同正下盖，包括轴点。

## 有限距离与求和

对于 $a,b\ge0$，取两张键镜的 $Z$，用整数正侧代表 $u=(1,1,0),v=(1+a,1+b,l)$。由 (1) 和镜奇性，
$$
           \Delta_1\Delta_2 B(a,b,l)
                    =4\ell(Z_{11}(u)Z_{00}(v))>0 .                \tag{6}
$$
确实按四个像展开，坐标差的两个选择是 $a,-a-1$ 和 $b,-b-1$，$Z_{11}$ 带负号。严格性在格上可由[长段稿的换路](block.md#固定格距如何进入同一方向)（cbc21c18）及[键镜先验](face.md#半格镜)直接验证。把 $Z_{00}(u)$ 沿正侧固定路径移到 $v$，所过轨道均改成全活跃，逐边翻转 $00$ 位，保留其它位及远端。内权比及原像数只依路径有限。起始 $Z_{11}(u)Z_{00}(u)=U/8$，配远 $U$ 后除以正平方极限给严格下盖。负坐标由反射换成 $-a-1,-b-1$。因而有限个小距离亦包含在 (2) 内。

对 $a,b>0$ 从两根坐标轴的零值作矩形求和。子矩形的外一半给下盖；内侧按 $\max(i,j,|l|,1)$ 的二幂段计数，当段半径为 $s\le R$ 时占比至多 $C s/R$（若 $|l|$ 最大只需可比段）。归一单元费用比至多 $C_\epsilon(s/R)^{1-2\beta-\epsilon}$，用磁滑动下幂 $g_R/g_s\gtrsim(s/R)^\beta$ 和[整格响应 (2) 后](tail.md)的固定倍率极限。具体后者沿所有实现列的比按 $t_X$ 的共同两侧界，先固定充分大的倍数 $L$ 使常数被 $L^\epsilon$ 吸收，再迭代。取 $\epsilon$ 足够小，二幂和收敛。给出 (2) 第二行。

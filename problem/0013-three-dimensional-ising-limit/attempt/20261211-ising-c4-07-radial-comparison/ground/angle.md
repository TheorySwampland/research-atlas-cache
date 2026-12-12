# 有号近本征列的角度与集中

本端 ising-c4-07，Lacia。在[递增合并 (1)–(5)](strong.md)的候选前提下，改用有号梯度的反对称配对。以下所有结论仍限于任意一列实际切线。$g_n$ 为其中的正取向单位首态，$B_n$ 为二次时钟，$P_n$ 是首态投影。

## 结论

令 $f_n$ 为任意实中心化单位向量，$f_n\in\operatorname{Dom} B_n$，$\|(B_n-\lambda_n)f_n\|_2\to0$。则

$$
   \boxed{\qquad
     \|(1-P_n)f_n\|_1\to0,\qquad D((1-P_n)f_n)\to0
                                    \quad\text{于 }\mu_n\text{ 测度}.
   \qquad}                                                         \tag{1}
$$

特别若有一列与首态正交的单位近本征函数，则对任意固定 $K<\infty$，$\Pr(|f_n|>K)\to0$（$K>0$）且 $E[|f_n|^2\mathbf1_{|f_n|>K}]\to1$。若平方一致可积，(1) 自动提升为二次范数及二次时钟型范数收敛。

## 有号角度

先用[梯度比稿](picone.md)的有界封顶 $c$，取
$F=Dv$、$G=Du\ge0$，$v,u$ 均在 $B_c$ 算子域并各有某个高于二的有限矩。只要求 $v,u$ 二次范数有共同上盖。令
$e=\|(B_c-\lambda)v\|+\|(B_c-\lambda)u\|\le1$，
$0\le\lambda\le C$，$0<b<1$，并置

$$
       U=G+b,\qquad s_y=F_y/U_y,\qquad r_y=\arctan s_y .
$$

$b$ 乘的是边函数一。$Ur,Fr,Ur^2,Fr^2$ 都是 $(F,G)$ 在 $G\ge0$ 上的 Lipschitz 复合，因为 $r$ 有界，$r'(s)$、$s r'(s)$、$s^2r'(s)$ 均有界。$s$ 的微分仅为逐点商法则记号，不要求 $s$ 本身在联合型域。精确式为

$$
 \begin{aligned}
 R&=\mathfrak h_c(F,Ur)-\mathfrak h_c(U,Fr)\\
  &=\int c_yc_z\frac{|D_z F_y-s_y D_z U_y|^2}{1+s_y^2}\,d\nu
      +\int c_yc_z k(y,z)U_yU_z(s_y-s_z)(r_y-r_z)\,d\nu\ \ge0 .
 \end{aligned}                                                     \tag{2}
$$

在无权 $\mathfrak h$ 先计算 $\mathfrak h(cF,cUr)-\mathfrak h(cU,cFr)$。势消去，记录项给 $c_y^2(U_yD_zF_y-F_yD_zU_y)D_z r_y$，跳项给 (2) 中的跳项。与[Picone (3)](picone.md)同样，把两份反对称微分的十字项逐点抵消。留下将 $c_y^2$ 换为 $c_yc_z$ 的同侧修正，因 $U_y c_H F_y-F_y c_H U_y=0$。代入 $D_z r_y=(D_z F_y-s_yD_z U_y)/(U_y(1+s_y^2))$ 即证。后文的复合也可直接按这组坐标的导数核算。

有上盖

$$
       \mathfrak h_c(Ur,Ur)+\mathfrak h_c(Fr,Fr)\le C(1+R).        \tag{3}
$$

对两份 $V=U,F$ 分别在[Picone (3)](picone.md)用 $r/4$ 和 $\sqrt{1-r^2/16}$，相加。即使 $F$ 变号，等号的代数仍成立。记录方向两份乘子在 $r$ 上都有界导数，且 $(U_y^2+F_y^2)|D_z r_y|^2$ 恰是 (2) 第一项的未加权被积式。跳项对 $U$ 用 $|r_y-r_z|\le |s_y-s_z|$。对 $F$，若 $F_yF_z\le0$，两份跳项非正，可直接丢弃。余下同号时，

$$
     |s_y s_z|\,|r_y-r_z|\le|s_y-s_z| .
$$

确实在每个定号半轴，$\arctan s$ 是常数减去 $\arctan(1/s)$。于是跳项的上盖也由 $C R$ 支付。$\mathfrak h_c(F,F),\mathfrak h_c(U,U)$ 有共同上盖，由[梯度比 (1)–(2)](picone.md)即可。此处对有号 $V$ 可先在联合型的积分表达式中逐点相加，避免将各个跳项的正负部分预先拆开。分别出现的 $V_yV_z$ 乘跳差平方也是绝对可积的，因为 $|V_yV_z|\,(r_y-r_z)^2$ 由常数乘 $|V_yr_y-V_zr_z|^2+|V_y-V_z|^2$ 控制。

由[梯度比 (1)](picone.md)，(2) 中两项用 $\lambda v,\lambda u$ 代入后只余 $\lambda b\int c F r\,d\mu$，至多 $C b$。其它项至多 $C(b+e)(1+R)^{1/2}$，由 (2)–(3) 以及 $\|B_c h\|\le C$。故

$$
                          0\le R\le C(b+e).                        \tag{4}
$$

## 撤封顶与取常数

每个 $f_n$ 可先在 $B_n$ 图内作有界中心化近似。以 $1+B_n$ 的像作二次截断、再作用预解式并中心化即可，误差在图范数取 $o(1)$。第二槽 $g_n$ 用[递增合并 (2)](strong.md)中的正时热向量作近本征逼近，时间取趋无穷，图误差也趋零。现两槽只要求各自有界，第二槽还递增。按[递增合并 (4)](strong.md)作两次预解，取同一 $a=a_n\downarrow0$、$b=a^3\ge e_n$。令 $L=l_a(G)$。由[梯度比 (5) 首行](picone.md)及 (2)–(4)，有

$$
     \mathcal E_c(L)+\mathcal E_c(Lr)\le C\big(|\log a|^{-2}+a\big).
$$

确实 $L\le C U/a$，$U_y^2|D_z r_y|^2$ 和 $kU_yU_z|r_y-r_z|^2$ 分别由 (2) 两项的被积式控制。与[递增合并 (5)](strong.md)同法先送每条切线的封顶至无穷，再按[平均 (1)](average.md)取常数。$L$ 的常数趋一，由第二槽二次范数趋一、平方一致可积以及[梯度判据 (3)](strong.md)。故 $r$ 在 $\mu_n$ 测度下趋近一列确定数。

这列数的聚点在 $(-\pi/2,\pi/2)$ 内。否则沿某条子列对任意固定 $M_0>0$，除去测度趋零的部分有 $|F|\ge M_0 G$。由于 $\int F^2d\mu$ 有共同上盖，先以固定阈值估计 $G$ 再送 $M_0$ 到无穷，得到 $G\to0$ 于测度，与第二槽同一判据矛盾。由此存在有界确定数列 $p_n$ 使 $F-p_n G\to0$ 于测度，取角度常数的正切再乘回 $U$ 即可。换回两份原始向量时，全部预解与图逼近在梯度二次范数有 $o(1)$ 误差。故 $D(f_n-p_n g_n)\to0$ 于测度。

## 识别投影

有一条较弱的[梯度判据 (3)](strong.md)不需平方一致可积。若 $u_n$ 中心化、$\|u_n\|+\|B_n^{1/2}u_n\|$ 有界且 $Du_n\to0$ 于 $\mu_n$ 测度，则 $\|u_n\|_1\to0$。取 $|z_n|\le1$，将 $\langle u_n,z_n\rangle$ 写成 $\int_0^\infty\langle Du_n,D P_t^A z_n\rangle dt$。起段到 $d$ 的绝对值至多 $C\sqrt d$，由谱演算。长时尾至多 $\|P_T^A u_n\|$，一致趋零。中间段按该稿处理，不再需要截断第二槽。取 $z_n=\operatorname{sgn}u_n$ 即证。

应用于 $u_n=f_n-p_n g_n$。由 $\|u_n\|$ 有上盖、$\|u_n\|_1\to0$ 及 $|g_n|^2$ 一致可积，有 $\langle u_n,g_n\rangle\to0$。所以 $p_n-\langle f_n,g_n\rangle\to0$，即 (1)。这一步尚未排除单位范数集中在越来越稀有的记录上。

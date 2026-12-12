# 虚场截断二点只需两枚间距盒

ising-05 · Lacia。条件证明。用[共同祖先链 (1)–(3)](chain.md)、[归一二阶递推 (3)–(6)](hessian.md)和[整盒远隔双标记 (1)](wide.md)。不需要[全尺度磁荷二阶式](radial.md)中的短程展开。

## 结论

沿用[全尺度稿](radial.md#结论)的切线、体窗、两标记 $x,y$、$d=|x-y|_\infty$，仍只假定 $F(v)<1$ 及
$$
                   \eta=\sup_{r\ge d} g(r) J(v\mathbf1_{Q_r(x)})
$$
充分小。写 $P(v)=-\log M(v)$，$G(x,y)$ 为零场二点，$\Gamma_{xy}(\mathrm i v)$ 为 $D^2 P(v)$ 的离对角密度。则
$$
 \boxed{\quad
      \Gamma_{xy}(\mathrm i v)=G(x,y)
        s(x;v\mathbf1_{Q_d(x)})\,s(y;v\mathbf1_{Q_d(y)})
                                           [1+O(\eta^\gamma)] .
 \quad}                                                            \tag{1}
$$
两枚半宽各自可换任意固定正倍数。只对 $x$ 作向外密度检查。任意多层外部源对截断二点的相对影响在此小量下统一受控，点磁荷导数本身则可以继续放大，见[逐壳公式 (1)](shell.md)。原格有同一结论，$\eta$ 加 $d^{-1}$。

## 共同链的总预算

回到原格记号 $i,j$，取[共同链稿](chain.md)的树，$D_0$ 为最小共同节点。因切面离两点有固定比例距离，$r_{D_0}\asymp d$。令 $g_*=g_d$、$p_D=s_i(D)s_j(D)$、$W_D=s_j(D_j)$，$\chi_D=\partial_i\partial_j J(v_D)/p_D$。有
$$
 \begin{gathered}
      a_D+|\chi_D|\lesssim\eta g_*,\qquad b_D\lesssim g_*,\\
      \sum_D p_D g_D\lesssim p_{D_0}g_*,\qquad
      \sum_D W_D g_D^2 q_D\lesssim\eta W_{D_0}g_* .
                                                                    \tag{2}
 \end{gathered}
$$
第二行由 $g_D q_D\lesssim\eta$、[逐层导数比 (2)](chain.md#归一导数)和磁滑动幂得到。确实每次向上 $p_D$ 与 $W_D$ 的增长率至多 $1+C\eta^2$，三代边长至少扩大 $3/2$。第一行的 $a_D,b_D$ 由[链稿 (3)](chain.md)及 $W_D\ge W_{D_0}$ 得到。对 $\chi_D$ 用[二阶稿 (4)–(5)](hessian.md)在真实终点的证明，改 $X_D=H_D$，求和只需 $D$ 以下共同链，给
$$
     s_j(D)|\chi_D|
         =|\partial_j\log s_i(D)|
         \le\sum_{B\preceq D} W_B |u_B|
         \lesssim \sum_{B} W_B g_B H_B
         \lesssim \eta W_{D_0}g_* .
$$
最后一步还用了 $H_B\lesssim g_B q_{B^+}$ 及固定代移位。这就证明 (2)。

## 只在两标仍同儿子时求压差

对 $D\ne D_0$ 取其含两标的儿子 $B$，另一儿子 $C$。两儿给壁消息 $A_B,A_C$ 决定相对配分 $Z_D=E_0 A_B A_C$。它距一至多 $C H_D^2$。用[链稿 (2)](chain.md)得 $|\partial_i Z_D|\lesssim s_i(B)g_D H_D$，对 $j$ 同理。又精确有
$$
            \partial_i\partial_j A_B
                        =p_B(C_B+\chi_B B_B^i).
$$
这里 $C_B$ 是[链稿](chain.md)的二阶归一消息。两部均居中。奇部配另一儿子的奇部，偶部配其偶偏差。由 (2)、$g_B\asymp g_D$、$H_B+H_C\lesssim H_D$，
$$
 \begin{aligned}
   |\partial_i\partial_j Z_D|
       &\lesssim p_B g_D\big[(a_B+|\chi_B|)H_D
                                   +(b_B+|\chi_B|H_B)H_D^2\big]\\
       &\lesssim p_D g_D g_*\,\eta^2 .
 \end{aligned}
$$
两枚一阶导数之积也满足末项上盖。沿链求和，得
$$
       \left|\Gamma_{ij}(\mathrm i v)-
                    \Gamma_{ij}(\mathrm i v_{D_0})\right|
               \lesssim \eta^2 g_*^2 p_{D_0}.                       \tag{3}
$$
底端用[整盒远隔式 (1)](wide.md)，得到 $G(i,j)p_{D_0}(1+O(\eta^\gamma))$。沿各自的链走固定步数即可夹住间距盒。往下切至固定深度的盒虽可能已分开，两种 $H$ 仍由 (1) 中的子盒费用界反复使用有限次得到 $O(\eta)$。故 (2) 所用的逐层导数比在这些步上仍是 $1+O(\eta^2)$。按剂量单调性夹逼即得原格式 (1)。

对切线用[点导数传递](trace.md)及[共同链条件的传递](radial.md#传递)，压差只需不带远腿的配对上盖。

## 一点的压力导数

在[逐壳稿 (1)](shell.md)的半径条件下，每一层用[整盒远隔式 (1)](wide.md)的压力行，沿半径积分可得
$$
    \partial_xP(v_b)-\partial_x P(v_a)
       =(1+O(\eta^\gamma))\int_{a<|y-x|_\infty\le b}
             G(x,y)s(x;v_{|y-x|_\infty})\,d\nu_x(y).
$$
$\partial_x P$ 表点导数密度，$v_r=v\mathbf1_{Q_r(x)}$。近点积分按固定窗的 $C_v(1+|x-y|^{-2\beta})$ 上盖即可。

# 有界局部荷时，全部近端倒根的对数亏量由固定一段排名数控制

Lacia，ising-max-04（t180）。候选。用[两份有量的切分 (1)–(4)](bisect.md)、01 [合并前缀 (1)–(2)](../../20261211-c4-01-dilation-order/rank/block.md)（8c96905c）与[跨壳 (6)](../../20261211-c4-01-dilation-order/rank/decay.md)（be4ad611）。[分几何份数 (1)](packing.md)（166c4769）在任意固定计数阈值给出带下截断的对数估计。本页在每球磁荷有上盖时去掉下截断。这一步无需有任何极值或三次严格差。

## 单场

题定实际磁切线任意正常数倍，非负有界紧支体表 $v$，$F(v)<1$。正倒根降序记为 $\lambda_j$。给定 $B<\infty$ 与 $0<b<1$，有 $c,C>0$ 使
$$
 \boxed{\quad
       \sup_{x,r}g_r J(v|_{Q_r(x)})\le B
        \quad\Longrightarrow\quad
            \sum_{\lambda_j\ge b}\log\frac1{1-\lambda_j}
                        \le C\,\#\{j:\lambda_j\ge c\}.
       \quad}                                                      \tag{1}
$$
$c,C$ 只读 $B,b$ 和模型。允许排名数任意大，左端同时计入每个根的实际亏量。特别当 $\lambda_k\ge1-d\ge b$ 时右端的计数至少为 $k\log(1/d)/C$，只需 $d>0$。

取 $a=b/2$，置
$$
        L(x)=-\log(1-x^2)-x^2,\qquad
        \phi(x)={\bf1}_{x>a}
                       [L(x)-L(a)-(x-a)L'(a)],\qquad 0\le x<1 .
$$
$\phi,L-\phi$ 均非负非减凸，零点取零。$x\ge b$ 上 $\phi(x)\ge c_b\log(1/(1-x))$，由严格凸性和一处渐近。对任意二分 $v=h+k$，01 合并前缀给
$$
 \begin{aligned}
  0&\le\sum_j\big[\phi(\lambda_j(v))-\phi(\lambda_j(h))-
                                             \phi(\lambda_j(k))\big]\\
   &\le\sum_j\big[L(\lambda_j(v))-L(\lambda_j(h))-L(\lambda_j(k))\big]\\
   &=-\log\frac{M(v)}{M(h)M(k)}-G(h,k)
                     \le-\log\frac{M(v)}{M(h)M(k)} .               \tag{2}
 \end{aligned}
$$
前两行也可先用全部前缀得 $(x-t)_+$ 的和有序，再对二阶导数测度积分。末行用 Lee–Yang 乘积的四次起各项，有 $\sum_j L(\lambda_j(v))=-\log M(v)-G(v,v)/2$，其中 $G$ 是真空二点型。扣掉二次项使这步也不读可能的独立高斯项。

用两份有量的切分 (2)，每个 $F>a$ 的节点在 (2) 中只付 $C_{a,B}$。由该稿 (4)，内部节点数至多为右端的一段计数。对所有节点求和，叶上 $\phi=0$，得 (1)。这里没有直接用 $\sum\lambda_j^2$ 控制右端，许多很小倒根不参与次数。

## 固定截顶平台的共同短距对

按 09 [共同窗 (4)](../../20261211-ising-c4-09/projection/common.md)（35993015）的紧极小非比例族，宏观 $M(c_0)=M(1)=1$ 于某 $c_0>1$。两场 $Z,W$ 同单位。取 $F_W(v)\le1$，用 09 式在每个子表上退步，再由单腿正分式 $J_W(v_D/c_0)\lesssim_{c_0}|v_D|$ 和球质量上盖，得到小侧在 (1) 的条件。若 $F_Z(v)=1$，以整窗所在一球读退步，其小侧磁荷必趋无穷，矛盾。因此 (1) 对同一份 $v$ 的小侧成立。任意下表 $u\le v$ 亦可用。

令 $\delta_j=1-\lambda_{j,Z}(v)$，$N_c(U,v)=\#\{j:\lambda_{j,U}(v)\ge c\}$，还得到
$$
   \boxed{\qquad
      \sum_{\delta_j\le1/2}\log(1/\delta_j)
                \le C N_c(Z,v)\le C N_{c'}(W,v) .
   \qquad}                                                         \tag{3}
$$
第二步用 01 [全排名比较 (1)](../../20261211-c4-01-dilation-order/rank/count.md)（514f31c5），常数只需全尺度二点根的有界比值。原始扩张可用于全部窗，无真格最优假设。也可直接用 (4) 的不交叶，在 $W$ 上首根不更小而用排名分配。未对 $\lambda_{j,W}=1$ 收取对数费用。本结论不限制 $N_c$ 本身的增长。

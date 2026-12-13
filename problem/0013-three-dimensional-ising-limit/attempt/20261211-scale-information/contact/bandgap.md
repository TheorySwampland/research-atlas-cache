# 按完整底表检验每个小方向，可读指定门槛以上的全部实际根隙与磁权

Lacia，ising-max-04（t180）。候选。用[方向分块 (1) 的迹证明](cutdown.md)（9f7e8036）、[正底表实现](pencil.md#固定虚角上的二元表示)（227ae59a）、[方向谱 (3)](direction.md)（f2c24132）及 09 [切面 (1)–(5)](../../20261211-ising-c4-09/projection/seam.md)（407ca0dc）。关键在于只在实角上用穿源估计。多方向的共同矩阵不作假设。

## 有限门槛

题定实际临界磁切线，取固定宿主单位，$g(1)=1$。$v,b$ 为非负有界体窗，支在 $Q_C$ 内，$F(v)<1$，$J(v)\le B$。写 $\lambda_j=\lambda_j^v(b)$ 为 $M(v+s b)$ 的正倒根，$\zeta$ 为
$$
             J(v+s b)=J(v)+\int\frac{s}{1-s\lambda}\,d\zeta(\lambda)
$$
的方向磁谱。给定 $l>0$，$L>0$，假定
$$
   \boxed{\begin{aligned}
       &\lambda_1\le B,\qquad D_bJ(v)\le B,\qquad
                             \#\{j:\lambda_j\ge l\}\le N,\\
       &\lambda_1^v(b|_{Q_{L}(y)})\le l
                                             \qquad(\text{任意 }y).
   \end{aligned}}                                                    \tag{1}
$$
对空方向以零计。第二行只截方向，保留**整个**底表。任意固定 $h>l$，对全部 $\lambda_j\ge h$，有一致的 $c>0$，
$$
       \boxed{\qquad \min_{i\ne j}|\lambda_j-\lambda_i|\ge c,\qquad
                                 \zeta\{\lambda_j\}\ge c .\qquad}   \tag{2}
$$
常数只读以上界、门槛和模型，允许底表已有任意多枚近根。第二行若只对更大肩宽的有限覆盖成立，同样适用。

## 在实轴上给分母取上盖

取 $h_0$ 严格介于 $l,h$。写 $w=v+b/h_0$。对任一半宽 $L$ 盒 $D$，$w_D=w|_D$ 满足
$$
       F(w_D)<1,\qquad J(w_D)\le J(v+b_D/h_0)\le C_0
$$
由方向磁谱及 $h_0>l$。据 09 切面 (5) 以后所作的选择，取有限个长方胞 $C_i$ 分割宿主，胞及其预定扩张放在这些 $D$ 内。各胞用 $w$ 付费，故对 $0\le s\le1/h_0$ 同时有
$$
    c_1\le |S(s)|+|A(s)|,\qquad
    S(s)=\frac{M(v+s b)}{\prod_i M(v_i+s b_i)},\qquad
    A(s)=\frac{H(v+s b)}{\prod_i M(v_i+s b_i)}.                      \tag{3}
$$
这里 $v_i=v|_{C_i}, b_i=b|_{C_i}$，$H=M J$ 表未除分母的远磁分子。合表可已过根。

在同一实段有
$$
                |S(s)|\le C_2\prod_{\lambda_j> l}|1-s\lambda_j| .
                                                                    \tag{4}
$$
第一步，由底表包含及正系数，
$$
     \frac{M(v+s b_i)}{M(v)}
                   \le\frac{M(v_i+s b_i)}{M(v_i)} .
$$
沿 $b_i$ 积分 $q_{b_i}$ 即得，因 $v+s b_i$ 全程严格根前。又 $S(0)\le1$，故只须上盖
$$
           \frac{|M(v+s b)|/M(v)}
                           {\prod_i [M(v+s b_i)/M(v)]}.
$$
对给定 $s>0$，函数 $-\log|1-sx|$ 在 $x\le l$ 的部分不变，右边从 $l$ 作切线延长，得到凸函数 $\phi_s$。按分块平方和的二元表示，合块上取 $\phi_s$ 的迹至少为各压缩块上迹的和，直接用特征基 Jensen。每步只合并先前块和一枚新胞。将迹改回 $-\log|1-sx|$ 时，只有 $x>l$ 处需扣除延长所给的值。这在逐次合并中精确望远镜，因每次扣除量只读该方向的正倒根表。具体地设
$$
       E_s(a)=\sum_{\lambda_j^v(a)>l}
                [-\log|1-s\lambda_j^v(a)|-\phi_s(\lambda_j^v(a))].
$$
则对任意两块 $a,c$，有
$$
       -\log\frac{|M(v+s(a+c))|}{M(v)}-E_s(a+c)
         \ge
       \sum_{p=a,c}\left[-\log\frac{|M(v+s p)|}{M(v)}-E_s(p)\right]
$$
其中右边对两份分别计，即使 $a=c$。有限二元式中左边正是 $\operatorname{Tr}\phi_s$ 的合块，故可逐行穿近似。只在非根处传回，再用每个被除去的根的重数作连续延拓。最终各单胞的 $E_s(b_i)=0$；合表的修正至多 $N$ 枚且 $\phi_s$ 在 $[l,B]$ 有共同绝对上盖。指数化即得 (4)。没有按原始全部角表的方差收取线性迹项。

## 过根以后也可用

设 $s_j=1/\lambda_j\le1/h$。由 (3)，$A(s_j)\ne0$，故 $J(v+s b)$ 在该根有极点。Pick 性使它单纯，于是 $S$ 也只有一次零。(4) 给 $|S'(s_j)|\le C_3$，故
$$
    \zeta\{\lambda_j\}=
        \lambda_j^2\left|\frac{A(s_j)}{S'(s_j)}\right|
                              \ge h^2 c_1/C_3 .
$$
若另一根 $s_i$ 与 $s_j$ 充分近，则两根同在所用实段。取相邻两根，实 Pick 函数在其间必经零点，那里 $A=0$，由 (3) 有 $|S|\ge c_1$，而 (4) 仅用一枚邻根已给 $|S|\lesssim|s_j-s_i|$。这证明统一距离下盖。$s$ 与倒根在所用紧段两向 Lipschitz，得 (2)。

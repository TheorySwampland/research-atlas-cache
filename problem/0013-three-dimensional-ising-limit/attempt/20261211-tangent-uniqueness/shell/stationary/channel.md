# 乘积报告的预测算子与对数上界

本页是有限报告表的概率和矩阵论证。[真面应用](grid.md)再验证输入。没有要求潜变量相互独立。

## 报告

先给出一份资料 $U$，再有潜记录 $W$。给定 $(U,W)$，按乘积律在有限个指标 $i$ 各取一枚有限表报告 $x_i$。固定依赖 $U$ 的参考概率 $b_i$，每份表都满支撑。给定 $(U,W)$ 的报告律随 $t$ 变化，
$$
       q_i(t)=b_i+e^t(q_i(0)-b_i),\qquad 0\le t\le t_* .
$$
假设在此段上 $c b_i\le q_i(t)\le C b_i$，固定 $t_*>0,c>0,C<\infty$。给定 $U$ 的报告联合法记为 $\rho_t(x)\prod_i b_i(x_i)$。还假设对每个 $i\ne j$，在给定 $U$ 及其余全部报告后，$x_i,x_j$ 的联合律 $\nu$ 与自身两边际满足
$$
 \left|\frac{\nu(a,b)}{\nu_i(a)\nu_j(b)}-1\right|
        \le \epsilon_{ij},\qquad
 \epsilon_{ij}=\epsilon_{ji},\qquad
             \sup_i\sum_{j\ne i}\epsilon_{ij}\le C_* .              \tag{1}
$$
上盖要在**变动后的整段**上成立。可以逐 $U$ 选择该矩阵，只需行和上盖一致。

在 $L^2(U,W)$ 中取任意有限维子空间 $\mathcal H$。对 $F\in\mathcal H$ 写
$$
  B_tF=E_t[F\mid U,x],\qquad
  \Phi(t)=B_t^* B_t,\qquad 0\le\Phi(t)\le I .
$$
伴随按 $t$ 时的报告律计算。$I_i^t$ 表在这份律中减去给定 $U,x_{-i}$ 后的条件均值。则
$$
 \boxed{\quad
        \sum_i\|I_i^0 B_0 F\|_2^2
          \le \langle F,\Phi'(0)F\rangle
          \le C'\langle F,-\Phi(0)\log\Phi(0)F\rangle .
       \quad}                                                       \tag{2}
$$
常数只依赖 $c,C,C_*,t_*$，与报告数、字母数和子空间维数无关。约定 $-0\log0=0$。以下按实二次空间证明，复数情形可取实部或极化。

## 一阶导数

暂时固定 $U$，省略下标 $t$。$P_i$ 表只按参考概率 $b_i$ 平均，$D_i=1-P_i$，$D=\sum_i D_i$。记 $g=B_t F$。按每个因子的一阶导数，
$$
  \rho'=D\rho,\qquad(\rho g)'=D(\rho g),\qquad
  g'=Qg,\quad Q=\sum_i Q_i,\quad
  Q_i g=\frac{D_i(\rho g)-gD_i\rho}{\rho}
                          =\frac{P_i\rho}{\rho}\,I_i^t g .
$$
这些导数在每份表上是有限和。固定报告数时，各密度对参考积的上下界、相对导数上盖只依赖报告数及 $c,C$，有二次可积的输入即能对 $U$ 积分。写 $m_i=(D_i\rho)/\rho$，$m=\sum_i m_i$，用同一字母表示乘法。报告二次空间中的伴随满足 $D_i^*=Q_i+m_i$，故 $N_i=D_i+Q_i$ 自伴且 $N_i1=0$。令 $N=\sum_i N_i$。直接求导得
$$
 \Phi'=B_t^* N B_t,\qquad
 \langle g,N_i g\rangle=
       E_t\!\left[\int (g(x)-g(x^{i\gets y}))^2\,db_i(y)\right]
                    \ge \|I_i^t g\|_2^2 .                           \tag{3}
$$
右端在固定 $x_{-i}$ 时，将原变量按条件律平均，另取 $y$ 按 $b_i$ 平均。差的平方至少给第一份方差。由此得 (2) 的第一段及 $\Phi'\ge0$。

## 二阶导数只需两张表

在二阶导数中用 $Q-D+m=D^*-D$，得到
$$
 \begin{aligned}
 \langle F,\Phi''F\rangle-\|Ng\|_2^2
    &=\langle (D^*-D)g,Ng\rangle+\langle g,N'g\rangle\\
    &=\langle g,([D,N]+N')g\rangle
      =\sum_{i,j}\langle g,K_{ij}g\rangle ,\\
 K_{ij}&=[D_i,N_j]+\partial_i N_j .                                \tag{4}
 \end{aligned}
$$
$\partial_i$ 只变动第 $i$ 个报告的参数，在当前表上使 $\partial_i\rho=D_i\rho$。$K_{ij}1=0$，反向也有 $\langle 1,K_{ij}g\rangle=0$。后者由 $\partial_i\langle 1,N_jg\rangle=0$ 在固定 $g$ 下给出，因为 $\langle1,D_i N_j g\rangle=\langle m_i,N_j g\rangle$。这两式也逐份其余报告条件成立，因在变动 $i$ 后其余坐标的边际不变，算子中只动 $i,j$。

核对误差对字母数一致。固定 $i,j$ 以外的报告后，$\rho$ 在以下计算中可改成条件密度 $r$。若 $i\ne j$，参考积为 $b_i\otimes b_j$，故 $c^2\le r\le C^2$。若 $i=j$ 用单表。显式地
$$
 \begin{aligned}
  Q_j g&=r^{-1}\big[(P_j r)g-P_j(rg)\big],\\
  (\partial_i Q_j)g
      &=r^{-1}\big[(P_jD_i r)g-P_j((D_i r)g)\big]
                              -r^{-1}(D_i r)Q_jg .
 \end{aligned}
$$
在参考积的二次范数中，$P_i,P_j,D_i,D_j$ 的算子范数至多一，乘法算子的范数由上确界控制。由这两个式子，$K_{ij}$ 对 $r$ 在上述上下界内是上确界到算子范数的一致 Lipschitz 函数。当 $i\ne j$ 且 $r$ 是两边际积时，$N_j$ 只作用第 $j$ 坐标，$\partial_i N_j=0$，故 $K_{ij}=0$。由 (1) 改回真实 $r$ 后其范数至多 $C_1\epsilon_{ij}$。对角上直接用 $C_1$。

由两侧常数均被消去，可在每个条件表的二次型中先减去条件均值。两表条件方差至多两份单表条件方差之和乘固定常数。在参考积下这由正交展开立即得到，回到真实条件表时用密度上下界和方差的最小二乘表示。因此在 (4) 求和后由 (1)、(3) 得
$$
   \langle F,\Phi''F\rangle+C_2\langle F,\Phi'F\rangle
                              \ge \|N B_t F\|_2^2 .
$$
可取 $C_2>0$。与 (3) 合并即得算子块不等式
$$
         \boxed{\qquad
       \begin{pmatrix}
          \Phi''+C_2\Phi' & \Phi'\\[2pt]
          \Phi' & \Phi
       \end{pmatrix}\ \ge\ 0 .
                \qquad}                                            \tag{5}
$$
的确在向量 $(F,H)$ 上，该型至少为 $\|N B_t F+B_tH\|_2^2$。这里需要保留整个矩阵，逐个向量的标量对数凸性不足以推出 (2) 的第二段。

## 矩阵最大值原理

作严格递增换元
$$
             s=\frac{1-e^{-C_2 t}}{1-e^{-C_2 t_*}}\in[0,1],
       \qquad
             X(s)=\frac{\Phi(t)+\delta I}{1+\delta},\quad\delta>0 .
$$
因为 $s''(t)+C_2s'(t)=0$，由 (5) 同余换元及 Schur 补得
$$
                   X''\ge X'X^{-1}X',\qquad 0<X\le I ,
$$
此处导数改用 $s$。取 $B=\frac12\log X(0)$。断言
$$
               X(s)\le e^{2(1-s)B}=X(0)^{1-s} .                    \tag{6}
$$
为证此式，先令 $Y(s)=e^{\eta s(s-1)}X(s)$，$\eta>0$。则 $Y''-Y'Y^{-1}Y'\ge2\eta Y>0$。取 $e^{-(1-s)B}Y(s)e^{-(1-s)B}$ 在闭区间上的最大本征值 $\lambda$。若 $\lambda>1$，最大点 $s_0$ 在内部，取该点的一枚归一最大本征向量 $v$，延用同一 $v$ 设 $w(s)=e^{-(1-s)B}v$。$f(s)=\langle w,Yw\rangle$ 在 $s_0$ 达最大值。由 $w'=Bw$ 在该点有
$$
 f''>
   \|Y^{-1/2}Y'w+2Y^{1/2}Bw\|^2
      +2\langle B^2w,Yw\rangle-2\langle Bw,YBw\rangle
        \ge0 .
$$
最后一步因 $Yw=\lambda e^{2(1-s_0)B}w$，$Y\le\lambda e^{2(1-s_0)B}$，右侧上盖与 $B$ 对易。矛盾。送 $\eta\downarrow0$ 得 (6)。

(6) 在 $s=0$ 是等号，故 $X'(0)\le -X(0)\log X(0)$。复原变量，送 $\delta\downarrow0$，由 $-x\log x$ 在 $[0,1]$ 连续即得 (2)，可取 $C'=C_2/(1-e^{-C_2t_*})$。无须 $\Phi(0)$ 可逆，也无需不同参数的预测算子相互对易。

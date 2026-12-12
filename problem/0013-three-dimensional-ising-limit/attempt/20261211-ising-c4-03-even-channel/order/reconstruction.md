# 一般三次外响应的单面重建公式

ising-c4-03，Lacia。版本 1，2026-12-11。固定题定实际磁切线 $X$，真面 $P=\{x_3=0\}$，面律 $\pi$。采用[单面检出](single.md)和[双孔消去](swap.md)中列出的候选输入、[球冠半径调整](extension.md#调整球冠表示的有效半径)。本页只要求 $H\in\mathcal N_X$ 的相容性、对称性及大球三次界。**不假定** $H$ 在 $P$ 上为零。

已知 $H_P$ 在 $P$ 的全部有界局部读数上的值，下面用有限面片、一个二点校准及收敛积分重建 $H$。场律输入可仅取 $\pi$，这时须使用 t13s [单面重构](../../20261211-tangent-uniqueness/fk/single.md)的全部输入先恢复 $X$。不另外假定大面片的系数 $\lambda_H(D)$ 收敛。

## 有限面片半密度的微分

沿用[局部重采样](resampling.md)的 $a,e,c,\nu_e,Y$，并允许[双孔稿](swap.md)的联合交换。取包含全部局部记录且半宽 $L$ 的大方片 $D\subset P$。把整面记录除孔内 $a$ 以外的部分分为 $d$ 和 $c'$，分别在 $D$ 内和 $D$ 外。环带 $e$ 已含于 $d$，$\nu=\nu_e$，双孔时取相应乘积。记

$$
   r_\infty(a)=\frac{d\pi(da\mid d,c')}{d\nu},\qquad
   r_D(a)=\frac{d\pi(da\mid d)}{d\nu},\qquad
   \mathcal M_D(J)(a,d)=\int J(a,b,e)
                       \sqrt{\frac{r_D(b)}{r_D(a)}}\,\nu(db).
$$

取有界可测核 $J(a,b,e)=J(b,a,e)$，先写实值，复值时线性延拓。若 $J$ 还读 $d$ 的其它固定局部记录也允许。$\mathcal M_D(J)$ 是有界面函数。它对应在 $H_P$ 方向上对局部矩阵元作微分。确实若 $h_D$ 是 $H_P$ 在 $D$ 上的密度，将 $(a,d)$ 的联合概率乘 $1+\varepsilon h_D$，在参考测度 $\pi(dd)\nu(da)$ 中取平方根，以核 $J$ 作纤维二次型，其在零的导数正是 $H_P(\mathcal M_D(J))$。此解释不改变参考律。

写 $Y$ 为一侧的联合交换权，$U_t(a)=E[A_t\mid d,c',a]$，$N_t=E\Gamma_P(A_1,A_t)^2$。定义

$$
 \begin{aligned}
  \mathcal R_H(J)&=H\left(\int J(a,b,e)Y\,\nu(db)\right),\\
  \mathcal B_*(J)&=\lim_{t\to\infty}\frac{1}{N_t}
       E_{d,c'}\iint J(a,b,e)\sqrt{r_\infty(a)r_\infty(b)}
          [U_t(a)-U_t(b)]^2\,\nu(da)\nu(db).
 \end{aligned}
$$

第二项只由 $X$ 决定，极限由[重采样稿 (7)](resampling.md)及[联合换元](swap.md#同时改动两孔)得到。这里它不随 $D$ 改变。若所有局部读数都在固定球内，权 $Y,Y^{-1},J$ 一致有界，则存在统一 $\delta>0$ 使

$$
 \boxed{\quad
    \mathcal R_H(J)=H_P(\mathcal M_D(J))
                     -\tfrac12\lambda_H(D)\mathcal B_*(J)
                     +O(C_H L^{-\delta}).
 \quad}                                                            \tag{1}
$$

只在这一类一致有界核上主张幂速率。对一般只知算子范数的局部算子，后面另用强逼近。

## 亲和度的一阶项消去

写 $v_D=\Pi_DY$，给定私有数取条件期望。由于 $b$ 可由环带和私有数产生，$v_D$ 可视为 $a,b,d$ 的函数。令 $\mu_d$ 为给定 $d$ 的 $c'$ 条件律。按重采样稿 (4) 和条件密度变换，

$$
 \begin{aligned}
  v_D(a,b,d)
   &=\frac{\int\sqrt{r_\infty(a)r_\infty(b)}\,d\mu_d(c')}{r_D(a)}
     =\sqrt{\frac{r_D(b)}{r_D(a)}}\,k_D(a,b,d),\\
  k_D(a,b,d)&=k_D(b,a,d)\le1 .
 \end{aligned}
$$

$k_D$ 是两份远端条件律的 Hellinger 亲和度。$u_Y=E[Y\mid P,\omega]$ 满足
$\Pi_D u_Y^2=r_D(b)/r_D(a)$，故

$$
       1-k_D^2=\frac{\Pi_D[(u_Y-v_D)^2]}{\Pi_D u_Y^2}
                  \le C L^{-2p},\qquad p=1+\kappa>1.
$$

这里用[重采样稿 (6)](resampling.md)的局部统一上盖。将一侧权换成交换后的倒数，得到

$$
 v_D(a,b,d)+1/v_D(b,a,d)
       =\sqrt{\frac{r_D(b)}{r_D(a)}}\,[2+O(L^{-4p})] .             \tag{2}
$$

这次相消允许付 $O(L^3)$ 的面片响应范数。

固定私有数后令 $J_D(Y,Y)=(Y-v_D)(\theta Y-v_D)$，星号表示再积掉私有数。用联合交换及 $J$ 的对称性，精确得到

$$
 \begin{aligned}
 H\big([(J/v_D)J_D(Y,Y)]_*\big)
   &=H_P\left(\int J(a,b,e)
       [v_D(a,b,d)+1/v_D(b,a,d)]\,\nu(db)\right)-2\mathcal R_H(J).
 \end{aligned}                                                      \tag{3}
$$

确实首项中的 $Y\theta Y$ 交换 $a,b$ 后，权的分母变为 $v_D(b,a,d)$。另两交叉项依镜面对称相等。末项本身只读面。用 (2) 得右端为 $2H_P(\mathcal M_D(J))-2\mathcal R_H(J)+O(C_H L^{3-4p})$。

对左端，把 $v_D$ 换为半宽 $l$ 的预测，误差由[重采样稿 (8) 后](resampling.md)的统一中心化界至多 $C C_H l^{-p}$。按[有限面片 (2)](../plane/slit.md)应用于第一端 $(J/v_l)Y$、第二端 $Y$，误差至多 $C C_H l^{3+\eta} L^{-\eta}$。所得 $\mathcal B$ 中再将 $v_l$ 换回 $u_Y$，费用仍至多 $C C_H l^{-p}$，因为权的误差在上确界下控制，且 $\mathcal B(Y,Y)$ 一致有界。主项正是 $\lambda_H(D)\mathcal B_*(J)$。取 $l=L^{\eta/(3+\eta+p)}$，得 (1)。可以取 $\delta=\min(4p-3,p\eta/(3+\eta+p))$。

## 用两点校准 $\lambda_H(D)$

令 $J_h=J_1J_2$ 正是[双孔稿](swap.md)中的两个反对称核的乘积，$M,K$ 固定如该稿，$h$ 充分小，$Y=Y_1Y_2$。令 $F_i$ 及 $L_i=A_h^{x_i}-\theta A_h^{x_i}$ 取该稿的值。定义不含未知体响应的三项

$$
 \begin{split}
  a_h &= E[F_1F_2]=E\left[\int J_h
                           \sqrt{r_\infty(b)/r_\infty(a)}\,\nu(db)\right],\\
  b_h &= E[L_1L_2],\qquad k_h=H(L_1L_2).
 \end{split}
$$

第一项等式用[双孔稿 (3)](swap.md)的交换，常数一作外权。$k_h$ 可由 $H_P$ 完全求出，因为 $H$ 的分离磁二点核只读距离，任意距离均可由 $P$ 上分离磁窗趋点求得。将该径向核按两个带符号的磁窗积分即为 $k_h$。$b_h$ 对普通期望同理，并有

$$
  b_h\asymp h^2/g(h)^2,\quad |k_h|\le C C_H h^2/g(h)^2,\quad
               \mathcal B_*(J_h)\gtrsim h^2/g(h)^2 .                \tag{4}
$$

前两项用二点解析与一阶镜像差各一次。第一项的下盖用轴距一附近严格负的径向导数，两个正窗的高度皆与 $h$ 可比。第二项也可按[双孔稿 (10)](swap.md)在固定共同大球外取密度，对两端分别投影。第三项是[双孔稿 (5)](swap.md)及 $N_t\asymp t^{-3}$。这些估计不使用单面消失假设。

双孔稿 (10) 同时给出

$$
  a_h=\ell_1\ell_2 b_h+O(h^{2+\gamma}/g(h)^2),\quad
  \mathcal R_H(J_h)=\ell_1\ell_2 k_h+O(C_H h^{2+\gamma}/g(h)^2).
$$

首式用普通场律，次式用 $H$ 的外密度和双孔稿 (3)。所以 (1) 给

$$
 \boxed{\quad
   \lambda_H(D)
    = \frac{2}{\mathcal B_*(J_h)}
       \left[ H_P(\mathcal M_D(J_h))-\frac{a_h}{b_h}k_h\right]
      +O\!\left(C_H[h^\gamma+L^{-\delta}h^{-2-2\beta}]\right).
 \quad}                                                            \tag{5}
$$

这里用 $g(h)\lesssim h^{-\beta},\ \beta<3/4$。双孔权及倒数的常数一致，故 (1) 中可同时令 $h\downarrow0$。取 $h=L^{-\delta/(2+2\beta+\gamma)}$，误差为统一严格负幂。把 (5) 代入 (1) 并令 $L\to\infty$，每枚局部核的响应 $\mathcal R_H(J)$ 只由 $X$ 和 $H_P$ 给出。两处用同一枚大方片和同一参考正窗，允许 $\lambda_H(D)$ 本身振荡。

## 从核到有界局部量子算子

对[单面检出稿 (2)](single.md)所述的局部纤维算子 $B$，定义

$$
                 \mathcal R_H(B)=H(\Phi_B).
$$

其中 $\Phi_B$ 用该稿 (3)。其局部支撑和二次范数结论与 $H_P$ 是否为零无关。若 $B$ 的核为 $J$，上式就是 (1) 的左端。对于一般复核，可先换成 $(J(a,b,e)+J(b,a,e))/2$，由 $Y\theta Y$ 换元及 $H$ 镜像不变，反对称核对 $\mathcal R_H$ 配对为零。特别地 $\mathcal R_H(B^\top)=\mathcal R_H(B)$，其中 $B^\top$ 是把 $B^*$ 用面复共轭共轭得到的转置。

对有界算子，按[单面检出稿 (3) 后](single.md)作逐纤维有限分割压缩，强收敛下 $\Phi$ 在二次空间中收敛。每个压缩先用 (1)、(5) 取大面片极限，最后再去压缩。转置逼近可取相同的实正交投影。故 $\mathcal R_H(B)$ 可由前述数据求出，不要求核上界对压缩次数一致。若局部支撑位于半宽 $r$ 的固定形状方片，$r\ge1$，

$$
                  |\mathcal R_H(B)|\le C C_H r^3\|B\| .             \tag{6}
$$

当同一算子有不同局部表示时，上式中的数相同。取正侧球冠代表和两套固定局部支撑，用单面检出稿 (2) 第二行，得到相同的球冠配对。令球冠半径趋无穷即得。此处并不主张两枚 $\Phi_B$ 点态相同。

## 重建任意有限张平行面

取 $s_j>0$，$1\le j\le n$，令 $a_0=0$，$a_j=\sum_{l\le j}s_l$。给定紧支有界连续面柱读数 $f_j$，置

$$
 \begin{aligned}
  B(\mathbf t)&= M_{f_0}\prod_{j=1}^n[U(t_j)M_{f_j}]
                                          \ U(-\textstyle\sum_j t_j),\\
  w_s(t)&=\frac{s}{\pi(s^2+t^2)}
                        \left(\frac{1+s}{1+\mathrm i t}\right)^6 ,
 \end{aligned}
$$

乘积按指标从左至右递增，$U(t)=e^{-\mathrm i tD}$，这里的 $D$ 为真面法向正能量生成元。则有绝对收敛公式

$$
 \boxed{\quad
     H\left(\prod_{j=0}^n f_j(X_{P-a_j e_3})\right)
       = \int_{\mathbb R^n}
                  \mathcal R_H(B(\mathbf t))
                     \prod_{j=1}^n w_{s_j}(t_j)\,d\mathbf t .
 \quad}                                                            \tag{7}
$$

写 $b_j=\sum_{l\le j}t_l$，则 $B(\mathbf t)$ 是各 $U(b_j)M_{f_j}U(-b_j)$ 的有序积，$b_0=0$。如[单面检出稿的局部化](single.md#有限实时间内的算子满足纤维条件)，局部纤维表示可取半宽 $C_{\mathbf f}(1+\sum_j|t_j|)$，算子范数至多 $\prod_j\|f_j\|_\infty$。在任意紧参数盒可共用一对方片。由 (6) 即得绝对可积。可测性也可由下文的球冠逐点极限取得。

在正侧选[调整有效半径的球冠](extension.md#调整球冠表示的有效半径)，半径 $R$ 趋无穷。按真面 Markov 性，(7) 左端的近似值为

$$
    R^3\left\langle u_{W_R}, M_{f_0}
                   \prod_{j=1}^n [e^{-s_jD} M_{f_j}]\Omega\right\rangle .
$$

以 $z_j$ 换 $s_j$，在各右半平面全纯有界，连续到边界。先乘 $\prod_j(1+z_j)^{-6}$，逐变量作 Poisson 积分，再除去实点上的因子。因此上述近似值精确等于 (7) 右端将 $\mathcal R_H(B(\mathbf t))$ 换成

$$
              R^3\langle u_{W_R},B(\mathbf t)\Omega\rangle
                    =R^3\langle\Omega,B(\mathbf t)^\top u_{W_R}\rangle
$$

所得的积分。这里球冠代表实值。若 $\max_j|t_j|\le R^{1/2}$，相应的 $\Phi_{B(\mathbf t)^\top}$ 都可支在半径 $R^{9/10}$ 以内，且二次范数有共同上界。由单面检出稿 (2) 的第二行及调整后的球冠逼近，这一替换在所取范围内的误差一致为 $o(1)$。其余区域中球冠配对至多 $C R^3$，而权的绝对尾积分至多 $C_{\mathbf s} R^{-7/2}$。真实 $\mathcal R_H$ 的尾项由于 (6) 也趋零。故得到 (7)。

法向积分或薄片和在二次空间逼近体窗，再用有界柱逼近，恢复所有有界区的二次读数。所需时间强连续性和法向积分见 t13s [真面分隔](../../20261211-tangent-uniqueness/fk/sharp.md)。这一重建也给出[单面检出 (1)](single.md)的另一种收尾，无须引用平行双面检出。

## 范围

以上公式只在同一实际切线上重建所给的相容外响应。对非零 $H_P$，(5) 右边的两个量尚未证明相等或趋零。即使 $\lambda_H(D)$ 消失，(1) 还保留有限片半密度的微分。尚未由此推出 Comparator C。采用本机 2026-12-11 21:34 的单面检出、双孔、重采样和球冠诸稿及所列上游版本。

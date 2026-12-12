# 键镜上彼此交换的酉算子与有号表

ising-04，Lacia。沿用[平面最近邻差](plane.md)的题定模型和候选前提。这里把反射配分的代价缩到一张显式有号表，并给出它的精确变分意义。若 C 失败，这份表模长总和的对数在某列上超过 $N c_H^2$ 的任意固定倍数。只读一份标量和的谱即可。第一节也适用于一般的有限正权，不用磁化场输入。

## 一条切缝

记一张有限镜面上的自旋为 $s_i,s_i'\in\{\pm1\}$。两侧其它资料先求和，所得正权为 $l(s),r(s')$。跨面只有逐站同位键，强度都是 $\beta>0$。省去无关常数后
$$
   P(s,s')=\frac{l(s)K(s,s')r(s')}{Z},\quad
   K=K_0^{\otimes m},\quad K_0=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix},
       \qquad \rho=e^{-2\beta},\qquad Z=l^{\mathsf T}K r .
$$
行列次序取正、负。用通常计数内积，$u=K^{1/2}l$，$v=K^{1/2}r$，故 $Z=\langle u,v\rangle>0$。令 $A$ 为面上任意被读站集合，$Y_i=s_i-s'_i$。设
$$
  J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
        c_\beta=\frac{\sqrt{1-\rho^2}}{2\rho}.
$$
$J_i$ 表分别在第 $i$ 处作用的 $J_0$，每个为反自伴，彼此交换。对 $\tau\in\{\pm1\}^A$ 置
$$
           \Pi_\tau=\prod_{i\in A}\frac{1+\mathrm i\tau_i J_i}{2},
        \qquad
           \nu(\tau)=\langle u,\Pi_\tau v\rangle/Z .
$$
这是一组正交投影的交叉配对，$\sum_\tau\nu(\tau)=1$。因 $K_0^{1/2}J_0 K_0^{1/2}=\sqrt{1-\rho^2}J_0$，有
$$
 \boxed{\begin{aligned}
   \nu(\tau)&=2^{-|A|} E_P\prod_{i\in A}(1+\mathrm i\tau_i c_\beta Y_i),\\
   \Phi(q)&:=\sum_\tau \nu(\tau)\exp\left(-\mathrm i\sum_i q_i\tau_i\right)
         =E_P\prod_{i\in A}(\cos q_i+c_\beta Y_i\sin q_i).
 \end{aligned}}                                                     \tag{1}
$$
$q_i$ 都为实数，$\Phi$ 是一枚酉算子相对于 $u,v$ 的配对，除以两向量内积。$l,r$ 各翻号偶时，表为实有号，因奇数个 $Y_i$ 的乘积均值为零。若 $l=r$ 则表为真概率。但不同侧时未假设它非负。

特别取一个共同角 $q$，只读整数 $\sum_{i\in A}\tau_i$ 的有号分布，记为 $\bar\nu$。以下 $\|\cdot\|_1$ 为总变差质量。定义
$$
     \mathcal D(l,r)=\log\frac{\|u\|\,\|v\|}{\langle u,v\rangle}
           =\tfrac12\log\frac{(l^{\mathsf T}K l)(r^{\mathsf T}K r)}
                                      {(l^{\mathsf T}K r)^2}.
$$
则
$$
 \begin{aligned}
 0\le\log\sup_q|\Phi(q\mathbf1)|
        &\le\log\|\bar\nu\|_1\le\log\|\nu\|_1\le\mathcal D(l,r),\\
 \log\|\bar\nu\|_1&\le\log\sup_q|\Phi(q\mathbf1)|+\tfrac12\log(|A|+1).
 \end{aligned}                                                      \tag{2}
$$
首行用正交分量的 Cauchy–Schwarz，次行用至多 $|A|+1$ 个系数和 Parseval。

### 最小化两份端点代价

若 $\{P_j\}$ 表任一上述投影分解，细表取 $\Pi_\tau$，标量表将同一整数和的投影相加，则
$$
 \inf_{\substack{B>0\\ [B,P_j]=0\ \forall j}}
       \frac{ \langle u,Bu\rangle^{1/2}
                     \langle v,B^{-1}v\rangle^{1/2}}{Z}
                =\sum_j\frac{|\langle u,P_jv\rangle|}{Z}.           \tag{3}
$$
$B$ 为正定自伴矩阵，不要求逐项非负。任意这样的 $B$ 不改变各分块的交叉配对，故 Cauchy–Schwarz 给下界。反向在每一块记 $a=P_j u,b=P_jv$。若内积非零，给 $b$ 乘一个单位复数使 $\langle a,b\rangle>0$。能选正矩阵 $B_j a=b$，只须在以 $a/\|a\|$ 为首向量的基里规定第一列，第一行共轭对称，其余对角块取足够大的正常数。于是两份二次型都等于内积模长。若正交，在 $a$ 方向取小特征值，在 $b$ 方向取大特征值，零向量略过。取直和及极限得 (3)。这一最小化可任意改变未读站的处理，只需与被保留的投影交换。

## 从酉角度读出实偏差

当 $A$ 内各处使用同一系数 $t>0$ 时，记 $Y_A=t\sum_{i\in A}Y_i$。任意 $\lambda\in\mathbb R$ 满足 $|\lambda|t\le1/4$，取 $q=\arctan(\lambda t/c_\beta)$。由 $|Y_i|\le2$，
$$
 \boxed{\quad
        \Phi(q\mathbf1)\ \ge\
             \exp(-C_\beta \lambda^2 t^2 |A|)\,
                                         E_P e^{\lambda Y_A}.
        \quad}                                                      \tag{4}
$$
确实每个乘子为 $\cos q(1+\lambda t Y_i)$，取对数后对 $|\lambda t Y_i|\le1/2$ 用 $\log(1+x)\ge x-C x^2$。特别对 $M>0$ 取 $\lambda=M/(2C_\beta t^2|A|)$，只要 $\lambda t\le1/4$，就有
$$
       \log\|\bar\nu\|_1\ge
                \frac{M^2}{4 C_\beta t^2|A|}
                              +\log P\{Y_A>M\}.                     \tag{5}
$$
这是对有号表的下界，未将其误作概率表。

另有直接的全实参数式。令 $E_x=\operatorname{diag}(e^x,e^{-x})$，则
$$
   \log\|K_0^{-1/2} E_x K_0 E_{-x} K_0^{-1/2}\|
             =\operatorname{arsinh}\frac{\sinh^2 x}{\sinh(2\beta)} .
$$
确实括号中矩阵的行列式为一、两对角元相等，两非对角元之和为 $2\rho(\cosh(2x)-1)/(1-\rho^2)$。行列式一的实二阶矩阵若两个奇异值为 $e^a,e^{-a}$，则 $4\sinh^2 a$ 等于对角差平方加非对角和平方。取张量积即有
$$
        \log E_P\exp\left(\sum_i x_iY_i\right)
           \le\mathcal D(l,r)+
              \sum_i\operatorname{arsinh}
                                  \frac{\sinh^2 x_i}{\sinh(2\beta)}.
                                                                    \tag{6}
$$
局部小系数时 (4) 用的是更小的标量表代价，(6) 则不需要小系数。

## 作用于同一键镜的星表

采用[平面稿](plane.md)的 $S,H,N,t$、两半势 $U_-,U_+$ 与改图 $P_*$。镜面耦合取 $\beta=\beta_c$。先在关于键镜对称的有限自由盒内积分，$l$ 和 $r$ 为两半格给定边界层的配分。对固定有限星表再自由耗尽，即得 (1)、(2)、(4)–(6)，因为式中只需有限多处的改图矩和有限扰动的配分。特别 $\mathcal D$ 的三个配分都除以旧全格配分后可取极限，
$$
 \mathcal D=\tfrac12\log
     \frac{E e^{U_-+\Theta U_-}\ E e^{U_++\Theta U_+}}
                              {(E e^{U_-+U_+})^2}.
$$
式 (3) 只在每个有限自由盒中取矩阵下确界，所得数值由右侧有同样极限。

若 C 失败，按[平面稿 (3)](plane.md#方差与分离)可取一列 $S\ge R^2$ 和一枚固定正方形 $D$，令 $A=\{i:p_i\in D\}$，则
$$
 \boxed{\quad
        \frac{\log\|\bar\nu\|_1}{N c_H^2}\ \longrightarrow\ +\infty,
             \qquad
        \frac{\log\sup_q|\Phi(q\mathbf1)|}{N c_H^2}
                                      \ \longrightarrow\ +\infty .
       \quad}                                                       \tag{7}
$$
对任意固定 $M$，(5) 中 $\lambda t=O_D(M c_H)\to0$，$1/(t^2|A|)\ge N c_H^2\asymp S^3$。尾概率的下极限正，故归一后下极限至少 $M^2/(4C_\beta)$。最后送 $M$ 到无穷。第二项直接用 (4)，甚至可只读 $|q|\le c_H\log S$ 的小角。若只在整张表上使用单一模板，则可取 $A$ 为全部位置，相应地要求试验可对每个枚举模板单独进行。

因此只须对标量表证明 $O(N c_H^2)$ 的对数模长上盖。不能从单个角度对应的算子酉性直接得到这一点，因为两侧的向量不同，分母为交叉配对。对称两份端点的原始费用 $\mathcal D$ 还含有各处星与自身镜像的局部重叠。下一页[固定密度稿](density.md)把标量角度收到每个密度仅一处。

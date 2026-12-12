# 分离磁矩的反向传播

沿用[条件投影 (1)–(10)](posterior.md)的记号及前提，并用 t13s [局部读数 (3)](../../20261211-tangent-uniqueness/transport/local.md)。全部为候选推导。比较两条双向实际轨道极限，每一条均来自同一临界自由态在向无穷远移动的分块层，中心时刻记为零。没有对两条轨道的过去取同一先验的耦合。

## 结论

固定 $\gamma\in(1/2,1)$，在[条件投影 (1)](posterior.md)中先选 $\theta\in(\gamma,1)$，再固定适用参数 $\rho,b$。同一 $b$ 可用任意固定的有限个磁阶。对紧支光滑的两两分离窗列 $\mathbf f=(f_1,\ldots,f_n)$，以一对固定非负非零分离窗 $(u_0,v_0)$ 归一，令
$$
      M_{\mathbf f}(X)=
       \frac{E_X\prod_i X(f_i)}{(E_X X(u_0)X(v_0))^{n/2}} .
$$
这里 $X$ 是中心时刻的磁切线，$q_h,j_h$ 是该轨道的条件比及第 $h$ 步使用的粗图表，$\delta_h=\min(1,\|q_h-\widetilde q_h\|_\alpha+\mathbf1_{\{j_h\ne\widetilde j_h\}})$。则存在 $\kappa>0$ 使
$$
    |M_{\mathbf f}(X)-M_{\mathbf f}(\widetilde X)|
       \le C_{b,\mathbf f}\sum_{k\in\mathbb Z}
                                 e^{-\kappa |k|}\delta_k^\gamma .   \tag{1}
$$
常数可在支撑、分离余量及窗的固定光滑界上一致取得。特别是任一固定实倍率下的这些读数只需把各测试窗和参考窗同时换元。证明中适当缩小 $\kappa$，可与磁阶无关。结论使用整条轨道，并未将单个 $q_0$ 认作磁场的充分统计量。

## 单点在过去的各层

固定不同的 $x_1,\ldots,x_n$，限制在一固定有界域且点间距有固定正下界。对 $h\le0$ 定义细根 $z_{i,h}=\lfloor b^{-h}x_i\rfloor$（逐坐标向下取整），它在下一层的偏移为 $u_{i,h}=z_{i,h}-b z_{i,h+1}$。从任意起点 $-m$ 令
$$
       F_{i,-m}=H,\qquad F_{i,h+1}=S_h^{u_{i,h}}F_{i,h}.
$$
总在对应根的局部坐标书写，乘积时把各读数平移回原根。由[磁荷换元 (7)](posterior.md)，$\lambda_h(F_{i,h})=1$。因此
$$
        \|F_{i,h+1}\|_\rho
          \le \tfrac14\|F_{i,h}-H\|_\rho+\|S_h^{u_{i,h}}H\|_\rho ,
$$
得统一的 $C_b$ 上界。若向更早处移动起点，在 $-m$ 比较的两读数磁荷都为一，差按每步 $1/4$ 收缩。因此固定 $h$ 时 $m\to\infty$ 有极限，下文沿用 $F_{i,h}$ 表极限。

设 $U_h=\sum_{k\ge h}2^{-(k-h)}\delta_k^\theta$。比较两轨道的同一递推。在 $h$ 层，$F_{i,h}-\widetilde F_{i,h}$ 的 $\lambda_h$ 荷至多 $C_b U_h$，由[条件投影 (8)](posterior.md)。减去该荷乘 $H$，再用 (7)、(8)，得
$$
       \|F_{i,h+1}-\widetilde F_{i,h+1}\|_\rho
          \le \tfrac14\|F_{i,h}-\widetilde F_{i,h}\|_\rho+C_b U_h.
$$
于是包括极限版本在内，对某个 $\kappa_0>0$ 有
$$
        \|F_{i,h}-\widetilde F_{i,h}\|_\rho
                    \le C_b W_h,\qquad
        W_h=\sum_{k\in\mathbb Z}e^{-\kappa_0|h-k|}\delta_k^\theta . \tag{2}
$$
可取 $\kappa_0=(\log 2)/2$。这一步用**各自的磁荷**定标，因此不会积累倍数差。

## 多点分离的误差

记根集为 $I_h=\{z_{i,h}\}$，定义读数
$$
        E_h=P_h\big(\prod_i F_{i,h}\big)-
                                      \prod_i P_h F_{i,h},\qquad h<0 .
$$
$P_h$ 对每枚平移后的读数给对应粗根的 $P_h^{u_{i,h}}$。允许不同根在末几步重合。对某个 $c>0$，常数只依赖已固定的参数及几何，有
$$
 \begin{aligned}
    \|E_h\|_\infty &\le C e^{-c b^{-h}},\\
    \|E_h\|_{\rho,I_{h+1}}&\le C,\qquad
    \|E_h-\widetilde E_h\|_{\rho,I_{h+1}}\le C W_h .
 \end{aligned}                                                       \tag{3}
$$
第一式从[逐字母混合](../channel/letter.md)得到。确实当最小根距 $D_h\gtrsim b^{-h}$ 足够大时，截断各读数到 $D_h/10$ 的半径，代价 $C e^{-\rho D_h/10}$。各截断支撑所触粗胞之间相距 $\gtrsim D_h/b$。给定整表后再固定远处所有隐藏资料，对任一读数的条件均值改动至多 $C(1+D_h)^3 e^{-c D_h/b}$，先逐个剥离，再减小指数即可。$b$ 已固定，距离小的有限层用常数。第二行由[条件投影 (1)](posterior.md)、(2) 及乘法不增加最大支撑半径的事实得到。

以 $\nu_h$ 记第 $h$ 层字母律，由[条件投影 (10)](posterior.md)及 (3)，
$$
   |\nu_{h+1}E_h-\widetilde\nu_{h+1}\widetilde E_h|
             \le C\min(e^{-c b^{-h}},\, (1+b^{-h})^C W_h).         \tag{4}
$$
此处用了 $1+\operatorname{diam} I_h\le C(1+b^{-h})$。取 $s=\gamma/\theta<1$ 作几何插值，幂函数的次加性给右端至多
$$
            C e^{-c' b^{-h}}
              \sum_k e^{-s\kappa_0|k-h|}\delta_k^\gamma .
$$

## 收敛的级数

对有限起点 $-m$，将各 $F$ 定义为相应的有限迭代。按 $P_h$ 逐次条件期望得恒等式
$$
 \begin{aligned}
   \left(\prod_{l=-m}^{-1}r_l^{-n}\right)
                \nu_{-m}\!\left(\prod_i H(A_{z_{i,-m}})\right)
      &=\nu_0\big(\prod_i F_{i,0}\big)
        +\sum_{h=-m}^{-1}\left(\prod_{l=h}^{-1}r_l^{-n}\right)
                                    \nu_{h+1} E_h .                 \tag{5}
 \end{aligned}
$$
从 $P_h(\prod_i F_{i,h})=r_h^n\prod_i F_{i,h+1}+E_h$ 即可检查各乘积的端点。$r_h$ 上下有正界，只依赖 $b$。故右侧求和项由 $C^{1+|h|} e^{-c b^{-h}}$ 控制。送 $m\to\infty$，左侧有极限 $K(\mathbf x)$，右侧成为相同的无穷级数。

每一轨道间的乘积系数差由[条件投影 (8)](posterior.md)至多 $C^{1+|h|}\sum_{h\le l<0}W_l$。与 (3) 第一式相乘，加上 (4) 的插值界乘 $C^{1+|h|}$，在 $h<0$ 上求和。因 $e^{-c b^{-h}}$ 吸收任意定指数，得
$$
            |K(\mathbf x)-\widetilde K(\mathbf x)|
                      \le C\sum_k e^{-\kappa|k|}\delta_k^\gamma ,  \tag{6}
$$
其中级数之外的首项使用[条件投影 (10)](posterior.md)及 (2)。可取 $\kappa=s\kappa_0/2$。以上估计统一于点的位置，且 $K$ 有界可测。并未要求它在各层的格胞边界连续。

## 识别为物理读数

取实现双向轨道极限的原格列。中心格宽 $R_0$ 在该列上趋于无穷，此处把中心重标为 $h=0$，用 $g_{R_0}$ 作为中心磁单位。固定 $m$，$N=b^m$，$R_{-m}=R_0/N$。原格上置 $a_h=m_{R_h}(H)$，则
$$
      \prod_{l=-m}^{-1}r_l^{-1}
              =\frac{g_{R_{-m}}}{g_{R_0}}\frac{a_0}{a_{-m}} .
$$
取共同子列使 $a_0\to a_*\in[c,C]$。按[局部读数 (3)](../../20261211-tangent-uniqueness/transport/local.md)，每个固定紧支光滑窗 $f$ 上有
$$
 \left\|
   \left(\prod_{l=-m}^{-1}r_l^{-1}\right)
            \int_{\mathbb R^3} f(x)H(A_{\lfloor Nx\rfloor})\,d^3x
    - \frac{a_0}{R_0^3g_{R_0}}\sum_z f(z/R_0)\sigma_z
 \right\|_2
           \le C_f N^{-\zeta} .                                   \tag{7}
$$
由格点采样换为整小胞积分的附加误差至多 $C_f N^{\beta-1}$，必要时缩小 $\zeta>0$。所有常数与起点 $R_{-m}$ 无关，只需该层已在实际轨道中。

对两两分离的 $f_i$，$N$ 足够大时，每一式 (7) 的两项都只读同一支撑稍扩后的原格自旋和相应的私有资料。不同扩张区间距仍有正下界，给定其中一个区域之外的其它测试区域，内区有界的相对密度可由[分离密度比较 (1)](../channel/block.md)取得。若形状并非小盒，预先分成固定个直径小于分离距离的子盒，对原格用允许共同钉值的版本逐块比较。各自使用的整细胞可一并收入相应区域，私有数给定原场后在不同区域独立。故 (7) 的误差进入混合矩时至多 $O(N^{-\zeta})$，用差项的一次范数及其它项的一致二次范数即可。

固定 $m$ 先送原格列至极限，有限字母的左侧乘积与 (5) 左侧积分一致。右侧乘积由混合矩收敛得到以轴距一二点归一的磁场 $X$ 的矩乘 $a_*^n$。再送 $m\to\infty$，用 (5) 的一致上盖得到
$$
     \int K(\mathbf x)\prod_i f_i(x_i)\,d^{3n}\mathbf x
                     =a_*^n E_X\prod_i X(f_i).                    \tag{8}
$$
参考二点的右侧有统一正下界，按滑动幂及正的非零窗直接得到。在左边取 (6) 的积分并用相应参考二点的 $n/2$ 次幂归一，$a_*$ 消去，即 (1)。轨道中有多个可能的仪器时，上式只要求沿同一条轨道选同一中心标量。

因此两个双向字母轨道逐层完全相同会推出其磁场律相同，使用分离矩决定律及紧性。只给出单个条件比相同时，(1) 仍需要其它时刻的信息。

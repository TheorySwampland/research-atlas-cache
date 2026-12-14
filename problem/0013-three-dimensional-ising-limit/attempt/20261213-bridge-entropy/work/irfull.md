# 全表范围的五阶真空扣除与三球恒等式

## 1　统一作用

采用[全表第 1–3 节](grbase.md)、[相容点代表](drpoint.md)、[三次搬移](irrenstep.md)、[五次局部递推 (2)–(3)](frmove.md)、[内团除法 (1)、(5)](frkernel.md)、[三球正性](irrenward.md)及各自候选输入。以下为纸面候选。固定实际伸缩固定的体端 $Q$，磁偶中心化径向谱底 $\lambda\in(1,2)$。选取磁偶、空间正交不变的正交归一初级态 $\mathcal O_i$，维数
$$
   1<k_i\le K,\qquad 2\le K<(3+\lambda)/2,\qquad
   p_i=3-k_i,\qquad p=3-K>1/2,\qquad
   \delta_s v=(s^{p_i}v_i)_i .
$$
表有限，允许只选其中一部分。取 $1<e<\lambda$，$2p+e>3$。在平直空间或半径 $s$ 的圆三球上用小球外预测 $O_i^\epsilon(x)$，物理距离用平直距离或弦长，体积是各自真实体积。单位三球以外，涉及**一致局部估计**时取 $s\ge1$。由[逐层稿第 1 节](uvsphereblock.md)和固定端谱，上确界模至多 $C\epsilon^{-k_i}$，真空中心化磁偶读数由小球传给同心大球外的上确界收缩至多 $C(l/R)^e$ 乘一次范数，取 $l\ll R\le c s$。适用较大的 $e$ 是固定端谱和固定比有界核的结果，不把它用作原格的统一指数。

对有界紧支复表 $f$ 记
$$
  A_\epsilon(f)=\sum_i\int f_i O_i^\epsilon,\quad
  D_\epsilon(f)=\sum_{n=2}^5 \frac1{n!}
                            \kappa_n(A_\epsilon(f),\ldots,A_\epsilon(f)),
  \qquad Z_\epsilon(f)=E_Q e^{A_\epsilon(f)-D_\epsilon(f)} .
$$
所有累积量在原真空中取，多线性不带共轭，包括四、五次，不能改成裸矩。

**结论。** 在每个固定有界域上，$Z_\epsilon$ 及其任意固定阶导数在 $L^\infty$ 表的有界球上一致收敛。极限 $Z$ 是整函数，实表上在每个上述球内有严格正下界。分离的共形换元给
$$
        Z_{\rm out}(f)=Z_{\rm in}\big((\Omega^{p_i} f_i\circ g)_i\big),
                                                                    \tag{1}
$$
其中 $g$ 为两空间域间的 Möbius 共形变换，局部长度倍率为 $\Omega$，支撑紧含在相应图内。这是[三次扣项 (1)–(6)](irrenkernel.md)在 $K$ 可越过 $9/4$ 时的版本。局部压力须另加有限部，见第 4 节。

## 2　为何只需扣到五阶

在[五次搬移 (2)–(3)](frmove.md)中关闭全部磁场，保留偶势与递推中的确定项。格宽 $l$ 到 $Bl$ 的子格势 $U_i=L_i+R_i$ 有模 $C l^p$，非线性余项至多 $C_* l^{2p}$。从本节起局部递推中的 $i$ 临时表示格号。新余项估计
$$
                  C B^{3-e} C_* l^{2p}+C_B l^{2p}
$$
由 $2p+e>3$ 闭合。固定 $M$ 时先选大倍率和常数，后取充分小终止宽 $l_*$。对于全程自选确定扣项 $C_\epsilon(f)=-\sum_{\rm 档}\sum_i\int_0^1 E G_i(t)\,dt$，将它加到指数中时取负号，使整条路径的导数项为 $D_i-G_i$，$D_i=\widehat U_i-U_i$。如[三次搬移第 3 节](irrenstep.md)，与已插入局部球分开的中心只付 $C_B l^{6p}$，相碰的付 $C_B l^p$。每层除掉当前插入数加一后有序积分费用至多
$$
                      C_{B,M}(l^{6p-3}+l^p) .
$$
这是可和的，因为 $6p>3$。按该节及[复插入](wallentire.md)的有限时间有序级数，$E\exp(A_\epsilon-C_\epsilon)$ 在任意固定复球有一致上界。实轴对数绝对值亦有一致界。终止势只剩固定多个，模有界。所有常数可在固定大小、固定局部几何内一致，支撑越大可取越小的 $l_*$。

为换回精确真空累积量，固定 $f=z f_0$，$\|f_0\|_\infty\le1$，在 $|z|\le M+10$ 取同一搬移。逐次对 $j=3,4,5$ 保持
$$
                   \|R_i^{[\ge j]}\|_\infty\le C_j l^{jp} .
$$
括号指删去 $z$ 次数小于 $j$ 的项，在每次归纳后可把复半径缩小一。确实，[五次递推 (2)](frmove.md)中的各 $G_{i,n}$ 是至少二次的有限个局部乘积和，其中每份 $U$ 及其预测都无常数项。总次数达到 $j$ 只需各因子的次数和达到 $j$，单因子计至 $j-1$ 即够。已知界和稍大盘的 Cauchy 估计给源项 $C_{B,j}l^{jp}$，旧余项的该部分仍居中且偶，合并只付 $CB^{3-e}C_j l^{jp}$，由 $jp>3-e$ 闭合。最后用 $j=5$ 的结论估计 $G$ 的至少六次项，得 $C_{B,M}l^{6p}$，各档合计有界。故 $C_\epsilon^{[\ge6]}$ 一致有界。另一方面小固定盘上 $E\exp(A_\epsilon-C_\epsilon)$ 取一处的对数支有界，因为零点取一且有更大盘上盖。其对数的二至五次项正是 $D_\epsilon-C_\epsilon^{[\le5]}$，于是
$$
                           |D_\epsilon-C_\epsilon|\le C_M .       \tag{2}
$$
这也解释为何五次递推可以用于**单独配分**，无须两份背景相除。

## 3　离开总对角以后

记不同标号的分离点累积量为 $C_{\mathbf i}(x_1,\dots,x_n)$，$\mathbf i=(i_1,\dots,i_n)$。对直径至多一的团作[内团除法第 3 节](frkernel.md)的最近距离树，$r_D,R_D$ 为子团及其母团的宽，$R_i$ 为单点母宽，低于截断的团照该稿压平。对 $n\ge2$ 有
$$
   |\kappa_Q(O_{i_1}^\epsilon(x_1),\ldots,O_{i_n}^\epsilon(x_n))|
    \le C_n\prod_j R_j^{-K}
                \prod_{\substack{D\ {\rm 内节点}\\D\ne {\rm 全团}}}
                                     (r_D/R_D)^e .                  \tag{3}
$$
适当固定倍的尺度截取隐含在常数中。这里**只去掉最外传递**。确实将全团的直接子团各自用真空形式矩除掉，取这些归一子团之积的期望再取形式对数，提取全部标号。原来各子团的对数都漏掉其它标签，不贡献。每个真空中心化子团的外预测按该稿所用的 $w_D(I)$ 收费。对数展开的额外重复子团只多出小于一的因子。全团若都挤在截断尺度，直接用各代表模。没有外磁端，故不需任何磁场指数。

各真子团 $m\ge2$ 的积分余幂为 $mp-3+e>0$。总团余幂是 $np-3$，当 $n\ge6$ 严格正。因此在紧域中每个固定 $n\ge6$ 有一致 $L^{1+\eta_n}$ 上盖，$2\le n\le5$ 加上总直径平方亦同，或只要总直径有正下界。证明可按[树体元](irrenkernel.md)逐层对二幂比积分。低于截断恢复细层只会放大上盖，因 $mK>e$。在分离点截断足够小时矩即为分离值。因此固定阶对数系数在 $n\ge6$ 收敛，小于六时全零，配分系数也收敛。用第 2 节复大盘和 Cauchy 控尾得第 1 节全部结论。共形换元直接在收敛的各阶分离累积量上进行。此法还允许测试在有界域内一致有界且依测度收敛，因为各固定阶系数一次可积。

## 4　可作局部拼接的有限部

以下表为实或复的光滑紧支表。记
$$
 d_n^2=\sum_{a<b}|x_a-x_b|^2,\qquad
 \rho_{\mathbf i}=\sum_{a=1}^n p_{i_a},\qquad
 S_{\mathbf i}=\int_{d_n(0,y)=1}
    C_{\mathbf i}^{\rm flat}(0,y_2,\dots,y_n)
                            \frac{d\Sigma(y)}{|\nabla_y d_n(0,y)|}.
$$
$2\le n\le5$，球上用弦长，$S_{\mathbf i}$ 总在平直空间算。角积分绝对可积，由 (3) 在去掉总对角的壳上使用并利用齐次性。令
$$
 c_\rho(\epsilon)=
  \begin{cases}
   \epsilon^{\rho-3}/(\rho-3),&\rho\ne3,\\
   \log\epsilon,&\rho=3 .
  \end{cases}
$$
定义
$$
 \begin{split}
  J_{\mathbf i}(f)&=\lim_{\epsilon\downarrow0}
     \left\{\int_{d_n>\epsilon} C_{\mathbf i}(x)
                  \prod_a f_{i_a}(x_a)\,d^nx
       +S_{\mathbf i} c_{\rho_{\mathbf i}}(\epsilon)
                              \int\prod_a f_{i_a}(x)\,dx\right\},\\
  \mathcal A(f)&=\log Z(f)+
        \sum_{n=2}^5\frac1{n!}\sum_{\mathbf i}J_{\mathbf i}(f),\\
  \mathcal C(v)&=\sum_{n=2}^5\frac1{n!}
              \sum_{\rho_{\mathbf i}=3}S_{\mathbf i}\prod_a v_{i_a}.
 \end{split}                                                        \tag{4}
$$
实轴取实对数，复数只在无零邻域取对数。$d^n x$ 表 $n$ 份体积。分离团的光滑紧域有一致估计，近总对角固定 $x_1$，用以它为心、在中心倍率为一的立体投影坐标。径向变量 $r=d_n(0,y)$，平直齐次核连同体积给 $r^{\rho-4} dr$ 乘角测度。球面因子在中心为一且无一次项，弦长 $d_n=r(1+O(r^2))$，误差在所有角度一致。测试乘积的线性项为奇，核和截面均为偶；剩余项付 $O(r^2)$。因 $\rho>1$，余项可积，得 (4) 存在和固定小图中 $C^2$ 有界球上的统一界。跨界时采用光滑截止，不把单位块上的跳跃表代入该式。

同理对 Möbius 换元，
$$
 \boxed{\quad
  \mathcal A_{\rm out}(f)=\mathcal A_{\rm in}(\widetilde f)
           +\int \mathcal C(\widetilde f(x))\log\Omega(x)\,dx ,
              \qquad \widetilde f_i=\Omega^{p_i} f_i\circ g .
        \quad}                                                       \tag{5}
$$
确实由两点弦长变换，$d_n(gx)=\Omega(x_1)r(1+r\,b(\theta)+O(r^2))$，其中 $b$ 在同时反转各差向量时变号，系数及误差对角度一致。径向下限可换成 $\epsilon/\Omega(x_1)$，首项改动的线性部分角平均为零，剩余 $O(\epsilon^{\rho-1})$。对此下限精确积分，$\rho\ne3$ 的幂差与局部反项在换元时的 $\Omega^{3-\rho}$ 因子抵消，$\rho=3$ 留下 (5)。在平直空间包含一个共振时，由 (5) 得小表压力的伸缩补偿，符号由 $\int_{\epsilon/\Omega}^{\epsilon}dr/r=\log\Omega$ 固定。

## 5　三球

设 $V=2\pi^2$，取常实向量 $v\ne0$，$f=\delta_s v$，$T_i=p_i f_i$，$U_i=p_i^2 f_i$，$D=s\partial_s$。定义
$$
 F_v(s)=\mathcal A_{\mathbb S_s^3}(v)
                   =\mathcal A_{\mathbb S_1^3}(f)+V s^3\mathcal C(v)\log s .
$$
写 $C_s$ 为单位球上 $\mathcal A''(f)[\phi T,\psi T]$ 在对角线外的核。则
$$
        B_v(s):=D(D-3)F_v(s)
          =\int_{z\ne w}(1-z\cdot w)\,dC_s(z,w)\ge0 .             \tag{6}
$$
$C_s$ 是非负 Radon 测度。在 (4) 的二阶微分中，两测试分离时所有局部反项不贡献，显式 $J$ 的二阶微分恰把真空二至五阶扣除加回，故这是截断真实作用下的分离连通二点极限。分离使总团直径有下界，(3) 允许删去任一反射面宽 $2\epsilon$ 的背景带，不改变极限。沿[三次三球稿第 2 节](irrenward.md)对交换两中心的反射面应用反射正性并平滑，即得对角外非负。用 $1-z\cdot w$ 检验时，(3) 的总直径平方积分保证显式项绝对可积；$\log Z$ 二阶导数在上确界乘积下有界，故按该稿 (3) 的 Fourier 论证可去掉薄对角。没有任何隐含二阶导数接触项。

最后按 (5) 取 $\Omega=(\cosh t+z_j\sinh t)^{-1}$，在 $t=0$ 求二阶导数，对 $j=1,\dots,4$ 求和。得
$$
   0=\mathcal A'[U-3T]+\sum_j\mathcal A''[z_j T,z_j T]
                                 +3V\mathcal C(f) .
$$
异常项因 $\sum_j\partial_t^2(\Omega^3\log\Omega)=3$。与 $D(D-3)\mathcal A(f)$ 相减，再加上 $s^3\log s$ 的微分，得 (6)。由[局部下界](irlocal.md)最后一节，(6) 在所有正尺度严格，且有大球定量下盖。

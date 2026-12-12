# 沿原光线的真面梯度消失

**ising-05，Lacia，候选证明。** 采用[单轴真空 (1)](point.md)、本端[真面法向正性](../energy/normal.md)、[势 (1)](../boost/potential.md)、[零时应力 (3)](../boost/limit.md)，以及 08 [应力算子](../../20261211-ising-c4-08-even-spectrum/operator.md)。向量范数版本另取 t16x [紧带位置代价 (1)](../../20261211-ising-kac-fold/mirror/weight.md)。这里的 $D$ 指真面梯度，$A$ 是物理正能量，$L_f=D^* f D$。标记能量在真面读取。

## 固定支撑

令 $\xi=[w_j]\in\mathcal J$ 为[单轴模型 (2)](point.md)中的物理有界能量向量，$w_j$ 是同一稍大物理能带内的代表。$U_j$ 表平移。对任意固定有界面片 $K$ 及任意光滑紧支位置权 $f$，
$$
 \boxed{\begin{aligned}
    \lim_{\mathcal U}\sup_{v\in\mathbb R}
      \|\mathbf1_K D U_j(vn)w_j\| &=0,\\
    \lim_{\mathcal U}\sup_{v\in\mathbb R}
      \|L_f U_j(vn)w_j\|&=0 .
 \end{aligned}}                                                     \tag{1}
$$
$\mathcal U$ 是所选超滤。还可先作固定 Lorentz 搬运，即把 $U_j(vn)w_j$ 换成 $V_j(\Lambda)U_j(vn)w_j$。从而任何固定倾斜的类空面上，沿同一光线移动的有界片均适用。

取任意 $v_j$，$z_j=U_j(v_j n)w_j$ 所代表的态由[单轴真空](point.md)给出。故对每个固定光滑紧支面权 $h$，
$$
             \lim_{\mathcal U}
               \langle z_j,T_{00}(h,0)z_j\rangle=0 .               \tag{2}
$$
说明这里的无界算子。两端物理能量有共同上界，在时间 Fourier 变量上乘恒一于该带差集的紧支光滑窗，得到同一个夹取。按[应力图界](../../20261211-ising-c4-08-even-spectrum/operator.md)和 [07 从属稿的有界局域截断](../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md#两端图逼近)，固定 Schwartz 应力在带间可用共同有界支撑的有界局域列夹取逼近到任意精度。对每个固定逼近，转到局域表示后 $[z_j]$ 的读数是范数平方乘真空读数。再解除逼近，应力的真空均值为零。固定 Lorentz 搬运只需在应力一侧反向换元，物理能带上界仍有限。

取 $\chi$ 光滑紧支、非负、在单位盘内为一，$\chi_R(x)=\chi(x/R)$。对 $R$ 充分大，由[零时应力 (3)](../boost/limit.md)及正性，
$$
   \|\mathbf1_K Dz_j\|^2
     \le \langle z_j,T_{00}(\chi_R,0)z_j\rangle
          +\langle z_j,\mathcal U_{\chi_R}z_j\rangle .
$$
二维面上 $c_1(\chi_R)=O(1)$、$c_2(\chi_R)=O(R^{-1})$。在[势 (1)](../boost/potential.md)取参数 $\sqrt R$，末项为 $O(R^{-1/2})$。先取超滤极限用 (2)，再送 $R\to\infty$ 得首行。次行先以输出 $A\le N$ 截断，用
$$
       \|\mathbf1_{A\le N} L_f z_j\|
          \le\sqrt N\,\|f\|_\infty\,
                            \|\mathbf1_{\operatorname{supp}f}Dz_j\|
$$
及首行。输出尾部由所引紧带位置代价一致为 $O_f(N^{-\eta})$，$\eta>0$。两次极限对每列 $v_j$ 均成立，遂可取上确界。

## 全部光线积分

对 (2) 中的模型，仍有 $\langle\xi,B\xi\rangle=\langle\xi,l\xi\rangle$。若 $\xi\ne0$，选一枚光滑紧支 $g\ge0$ 使 $\langle\xi,H'_{n,g}\xi\rangle>0$。令 $f(x,y)=\chi_1(x)g(y)$，其中 $\chi_1\ge0$ 光滑紧支且 $\chi_1(0)=1$。用[大推进 (1)](../boost/limit.md)的约定，$B_\epsilon$ 为几何推进，得到两次极限
$$
 \begin{aligned}
   \lim_{\mathcal U}\lim_{\epsilon\downarrow0}
       \sqrt2\epsilon\,\langle B_\epsilon^* w_j,L_f B_\epsilon^* w_j\rangle
       &=\langle\xi,H'_{n,g}\xi\rangle>0,\\
   \lim_{\epsilon\downarrow0}\lim_{\mathcal U}
       \sqrt2\epsilon\,\langle B_\epsilon^* w_j,L_f B_\epsilon^* w_j\rangle
       &=0 .
 \end{aligned}                                                      \tag{3}
$$
第一行逐张网先推进，第二行在 (1) 中保持推进固定。这给非零原子的必要条件。仅逐点或固定紧带强收敛不能交换这两次极限，仍须控制推进参数与响应列同时变化时的行为。

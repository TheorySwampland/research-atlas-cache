# 截锥的强预解连续性

Lacia，ising-02。采用[有界位置乘子 (1)](operator.md)、[抛物线通量 (1)–(2)](quadratic.md)和各自上游。取 08 [增广网 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)及[截锥分解 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)的符号和候选结论。切线间的强弱收敛按[共同磁测试](weak.md#结论及收敛约定)读取。

## 结果

若 $X_i\to X$ 为任意实际磁切线列，$\xi_i\to\xi$ 强，则对每个 $F\in C_b(\mathbb R)$，
$$
 \boxed{\qquad
      F(Q_i)\xi_i\to F(Q)\xi\quad\text{强},\qquad
      Q=b(Y^2+\kappa).
      \qquad}                                                      \tag{1}
$$
这里 $Q=0$ 于 $b=0$。若各向量均在 $b>0$ 内，则同一结论适用于 $F(\kappa)$ 及 $F(\Lambda)$，$\Lambda=\sqrt\kappa$。特别有强预解收敛。对截锥参数 $c>0$，$\Delta_c^{it}$ 的作用随切线强连续，允许同时令 $c_i\to c,\ t_i\to t$。同样适用于相应模共轭及实闭子空间的实正交投影。

## 先在右楔的公共测试上去掉二次截断

令 $\psi_i=A_i\Omega_i$，$A$ 为右楔内紧支磁场多项式。则
$$
      \sup_i \|Q_i^j\psi_i\|<\infty \quad(j=0,1,2,\ldots)
$$
由[抛物线通量稿末段](quadratic.md#取极限)。若 $C$ 是左楔固定磁多项式，则
$$
   \langle C_i\Omega_i,Q_i\psi_i\rangle
                           \longrightarrow\langle C\Omega,Q\psi\rangle .
$$
事实上先在两边以 $H_{g_R}$ 代替 $Q$，$g_R(y)=y^2 e^{-y^2/R^2}$。对固定 $R$，由[弱读数稿 (2)](weak.md#逐条的磁多项式通量)收敛，再由[统一截断 (1)](quadratic.md)送 $R\to\infty$。由左楔测试复张成稠密及一致范数界，$Q_i\psi_i$ 弱趋于 $Q\psi$。故与强收敛列 $\psi_i$ 的配对收敛。

令 $L_{i,R}=Q_i-H_{g_R,i}$。它与 $Q_i$ 强对易且 $0\le L_{i,R}\le Q_i$。同楔配对中，$H_{g_R,i}\psi_i=h_{g_R,i} b_i\psi_i$ 对固定 $R$ 强趋于 $H_{g_R}\psi$，由[有界乘子 (1)](operator.md)。$b_i\psi_i$ 的强连续性用共同磁测试的高能量上盖。于是
$$
 \lim_{R\to\infty}\limsup_i
          \|L_{i,R}^{1/2}\psi_i\|^2
       =\lim_{R\to\infty}
          \langle\psi,(Q-H_{g_R})\psi\rangle=0 .
                                                                    \tag{2}
$$
还可将该式中 $L^{1/2}$ 换成任意固定正次幂。小于半阶用普通范数插值，大于半阶用 $Q_i$ 的更高统一幂界和强交换。特别由 $\psi_i$ 的共同测试性质和已证的 $H_{g_R,i}$ 强连续性得到 $Q_i\psi_i\to Q\psi$ 强。这里未把任意强收敛列直接代入无界 $Q_i$。

## 强算子极限

对固定 $R$ 及实 $s$，$e^{isH_{g_R,i}}$ 保持任意强收敛列。这在离开 $b=0$ 的有界 $b$ 紧带由 $h_{g_R,i}$ 的强连续性及有界谱演算给出。在 $0\le b\le\epsilon$ 的部分与恒等之差至多 $|s|\epsilon\|g_R\|_\infty$，$b$ 的大端可先用连续谱窗一致截去。于是固定截断的酉群有此性质。按 (2)，
$$
        \|(e^{isQ_i}-e^{isH_{g_R,i}})\psi_i\|^2
                               \le 2|s|\|L_{i,R}^{1/2}\psi_i\|^2 .
$$
故 $e^{isQ_i}\psi_i\to e^{isQ}\psi$ 强，且 $s$ 可在紧段上同时变化。右楔公共测试的复张成稠密，由酉性即得对全部强收敛列的结论。对光滑紧支谱函数用 Fourier 反演，对一般连续有界函数再由总质量等于向量范数平方去谱尾，给出 (1)。

$Q,b$ 与零旋转生成元 $bY$ 强对易。三者的联合酉群有上述强收敛性，故在 $b>0$ 上亦可取
$$
                   \kappa=Q/b-(bY)^2/b^2.
$$
确实先用光滑 $b$ 窗离开零端，再作联合有界连续函数演算，最后由强收敛列及其极限均在 $b>0$ 去窗。这里有界函数只需在实际联合谱上定义，例如可先将右侧换成其正部。$\Lambda$ 同理。

最后，截锥实空间为 $e^{icQ}K(W)$，其模群为 $e^{icQ}\Delta_W^{it}e^{-icQ}$，模共轭也由同一酉共轭。楔群是固定的 Poincaré 推进，楔反射在公共磁表上强连续。对标准实空间的实正交投影可用
$$
                 P=(1+\mathcal J\Delta^{1/2})(1+\Delta)^{-1}.
$$
确实右边按两项读为有界实线性映射，其像在 Tomita 算子的不动空间，在该空间为恒等，且由 $\mathcal J\Delta\mathcal J=\Delta^{-1}$ 对实内积对称。对楔而言两个谱函数是推进频率的连续有界函数，故投影强连续，再用同一截锥共轭即得全部结论。

**范围。** 这里使用的是 08 代数稿的增广截锥。未据此认定任意交代数或区域代数在变化切线时都连续，亦未证明逐切线的模群就是全局几何伸缩。

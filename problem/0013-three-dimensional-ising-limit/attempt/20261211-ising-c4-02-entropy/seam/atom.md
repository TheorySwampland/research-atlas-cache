# 一枚非负远窗检出全部应力标签上的横向原子

ising-c4-02，Lacia。本页改用伸缩不变概率和增广网，接续 ising-c4-06 的 [原子平方核 (1)–(4)](../../20261211-c4-06-exterior-response/light/diagonal.md) 与 [单位置零集 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md)。上游工作稿均按候选。下面的等价只涉及带剪切标签的支撑，不能由此认定全内部空间的条件位置概率无原子。

## 结论

令 $\mu$ 的共同交换表示为 $\int^\oplus\mathcal K_\omega\,d\rho(\omega)$，其中 $\rho$ 可取有限控制测度，位置条件概率为 $p_\omega$。令
$$
 \mathcal A=\{\omega:\exists x,\ p_\omega(\{x\})>0\},\qquad
                        P_{\rm at}=\mathbf1_{\mathcal A}.
$$
这个投影可由 $P_2=\int p_\omega(\{x\})p_\omega(dx)$ 的正支撑给出。取 [接触稿 (1)](../contact.md) 的 $Z_r=Z-v_r$，$\Lambda=\sqrt\kappa$，$J_t,J_w$ 是两张剪切质量嵌入。任取一枚非负、不恒零的 $g\in C_c^\infty(\mathbb R^\times)$。下列条件等价。

1. $\displaystyle\liminf_{R\to\infty} R^5\|G(g(\cdot/R))Z_1\|^2=0$。
2. [原子平方核](../../20261211-c4-06-exterior-response/light/diagonal.md) 的 $\beta$ 恒零。
3. $P_{\rm at}J_t=P_{\rm at}J_w=0$。

条件 3 意为凡剪切标签能读到的共同谱点上，标量条件概率几乎处处为无原子。若有原子，则每个这样的 $g$ 所测极限都严格为正。$G(f)=\int f\,d\mu$。

## 证明

由 [06 的齐次分解 (3)](../../20261211-c4-06-exterior-response/light/diagonal.md#零点的限制)，第 1 项的下极限其实是 $\beta(g\otimes g)$。若为零，则任意正倍率与镜像下对应的非负窗也有相同的零值。用这族中可数多枚窗的正集覆盖两个开半轴。任意两枚间的交叉项由二次型 Cauchy 为零，正测度 $\beta$ 因而恒零。

设第 2 项成立。对全部离零紧窗 $g$，有
$$
  \int\sum_{x:p_\omega(\{x\})>0}
       p_\omega(\{x\})^2\|B_g(\omega,x)\|^2\,d\rho(\omega)=0,
 \qquad
 B_g(x)=-\int_{\mathbb R}\varphi(q)q^2 e^{-iqx}Z_q\,dq ,
                                                                    \tag{1}
$$
其中 $g(y)=\int\varphi(q)e^{iqy}dq$，第二式先在任一正长度带上读。为避逐矢量选版本，取正整数 $n$，令 $E_n=\mathbf1_{\{1/n\le\Lambda\le n\}}$，并在 [膨胀空间](../../20261211-c4-06-exterior-response/scalar/mass.md#结论) 上令 $X$ 为位置乘子、$\iota$ 为常截面等距嵌入、$w(\omega,x)=p_\omega(\{x\})$。于是
$$
                    f_n(q)=q^2\sqrt w\, e^{-iqX}\iota E_n Z_q
$$
是一个连续的 Hilbert 空间值函数。[接触稿 (3)](../contact.md#零质量边界值) 的参考长度表达和单侧谱尾给
$$
          \|E_n Z_q\|\le C_n(1+|q|)e^{-c_n|q|}
                             \qquad (|q|\ge1).
$$
例如先限制参考长度 $s>1/n$，再取两份指数波的二次范数；固定阈值可缩小一半避开端点。$q\to0$ 由 $v_q$ 的二次范数连续性。因而 $f_n$ 可积。由 (1)，$\int\varphi(q) f_n(q)dq=0$ 对所有上述 $g$ 成立。所以 $f_n$ 的逆 Fourier 变换仅支于零点，连续性迫使它为零，故 $f_n(q)=0$ 对每个 $q$ 成立。

回到谱点得 $P_{\rm at}E_n Z_q=0$，因为对原子事件 $\int w\,dp_\omega>0$。在带上先用 $q=0$ 得 $P_{\rm at}E_n Z=0$，再用 $Z_q-Z=-v_q$ 和穷尽得 $P_{\rm at}v_q=0$。这里 $v_q$ 在零长度分量为零，采用 [07 完整向量 (1)](../../20261211-ising-c4-07-radial-comparison/global/vector.md) 和 [06 的单位置公式](../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置)。取 $v_q\pm v_{-q}$，按 07 末节的 Stieltjes 稠密论证分别得到 $P_{\rm at}J_t=P_{\rm at}J_w=0$。

反之，若第 3 项成立，则 $P_{\rm at} E_n Z=0$，由接触稿用 $J_t H_0(\epsilon M)$ 的稳定值即可。各 $E_n Z_q$ 同样被消去，故 (1) 为零，$\beta=0$。

## 必需的稀有条件概率

取固定紧环 $I$，定义 $a_R(\omega)=R^2p_\omega(R I)$。第 1 项的一个充分条件是
$$
   \lim_{R\to\infty}(\log R)^m\ \sup_{\omega\ \text{在剪切支撑上}}
                  \frac{a_R(\omega)}{1+\Lambda(\omega)^m}=0
           \quad\text{对某个固定 }m\ge0,
                                                                    \tag{2}
$$
其中 $I$ 内取一枚合格的 $g$。上确界为本质上确界。确实设 $R>2$，$\Lambda\le C_0\log R$ 上 $a_R=o(1)$，而
$$
               R^3\int p_\omega(RI)\,\|Z_1(\omega)\|^2d\rho=O_I(1)
$$
由 [06 单位置尾](../../20261211-c4-06-exterior-response/light/isometry.md) 给出。在 $\Lambda>C_0\log R$ 用指数尾和 $p_\omega\le1$，选足够大的 $C_0$。这说明第 1 项。特别，若某个 $\epsilon>0$ 有
$$
               \int |x|^{2+\epsilon} p_\omega(dx)
                         \le C (1+\Lambda(\omega)^m)
$$
在剪切支撑上成立，则其上没有任何原子。这里只排除这种额外的一致矩界与有原子同时出现。二阶矩本身恰差了一阶严格增益。

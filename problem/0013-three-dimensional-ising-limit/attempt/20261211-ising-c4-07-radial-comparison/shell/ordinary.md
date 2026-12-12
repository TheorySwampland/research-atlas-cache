# 统一速率一热浴的真实时间常数

采用[短时环境极限 (1)–(6)](environment.md)、[精确边权 (1)–(6)](metric.md)、[有号预测标定 (1)](calibration.md)、[特殊权热浴](heat.md)和 t15j [原格热浴比较 (1)](../../20261211-ising-c4-05/layer.md)的全部候选输入。记 $T$ 为真实一步平移的条件期望，$B=I-T^2$，$L=\sum_i(I-E_i)$ 为同一整层上的**速率一**单站热浴非负生成元。$\mathcal D(f)=\langle f,Bf\rangle$，$\mathcal E(f)=\langle f,Lf\rangle_{\rm form}$。没有采用伸缩协变性。

## 常数和结论

沿用[环境稿](environment.md)的 $\widehat\gamma,\widehat{\mathcal H}$ 及 $\mathscr G_\infty=L^2(\widehat\gamma)$。令 $\Pi$ 为该算子的零空间投影，置
$$
       W=\Pi 1,\qquad u_2=E_{\rho_{2,0}}U_0,\qquad
                     \gamma_*=\frac{u_2}{\|W\|_{\mathscr G_\infty}^2}.
$$
$U_0$ 为[同一行函数 (2)](metric.md)，$\rho_{2,0}$ 为 t15j 的二次响应环境律。则 $W>0$ 几乎处处，$0<\gamma_*<\infty$。对任意 $0<t_0<t_1<\infty$，
$$
 \boxed{\quad
   \lim_{R\to\infty}\
   \sup_{t_0\le t\le t_1}
   \ \sup_{\substack{|F|\le1\\F\text{ 只读半宽 }R\text{ 的面片}}}
        \big\|e^{-t\gamma_*R L/2}F-T^{\lfloor tR\rfloor}F\big\|_2=0.
        \quad}                                                     \tag{1}
$$
$F$ 可读取该面片上的每一个自旋。常数 $\gamma_*$ 在原格上确定，不依赖切线。不在此断言 (1) 有正幂速度。

因此在任一实际切线 $X$，按[特殊权热浴 (4)–(5)](heat.md)的强、弱收敛约定，$\gamma_* R L/2$ 的预解式强收敛到真实面生成元 $A$ 的相应预解式，并且 $\gamma_*R\mathcal E/2$ 按 Mosco 意义趋于 $\|A^{1/2}\cdot\|^2$。原格统一热浴在该时间换算下，局部面柱函数的有限时间联合分布也和物理整面相同地收敛。上述推论的证明直接用 (1) 代换所引稿的 (1)。

## 双后验的对偶误差

在下文取任意 $\|F_R\|_\infty\le C$，水平支撑半宽至多 $C R$、高度至少 $cR$，$f_R$ 为给定零层的预测。允许高度更大而无上限，常数只依给定的 $C,c$。简记 $f=f_R$，$x_i=D_i f$。置
$$
       V=\frac{E_\pi[U_0\mid\eta_{\ne0}]}{a_0},\qquad
       V_i=V(\theta_i\eta).
$$
这是[统一热浴稿](spin.md)中边空间允许的乘子，不读取标记站自身。由[双后验 (3)](metric.md)，$V\in\mathscr G_\infty$，且对[环境稿 (3)](environment.md)的 $\iota_R$ 记法有
$$
              \sqrt R\, V_i x_i\ \longrightarrow_* V .
$$
确实以 $U_0^m$ 代 $U_0$ 后的乘子连续。取条件均值时在 $\rho_{2,i}^n$ 下仍用 $\pi$ 的同一单站条件率。由 $|x_i|\le C h_i^{n_i}/g_{n_i}$、$R\sum_i d_i^{-3}\le C$ 和双后验 (3) 对所有 $n_i$ 一致的二次逼近，就得到此式。这里 $d_i,n_i$ 如[标定稿](calibration.md)。

对任意 $g\in\operatorname{Dom}D$，有某个 $\epsilon>0$，
$$
 \boxed{\quad
 |\langle Dg, V D f\rangle_{\mathscr G}-\langle g,B f\rangle_\pi|
            \le C R^{-1/2-\epsilon}\mathcal E(g)^{1/2}.
       \quad}                                                      \tag{2}
$$
先在柱函数上看。$V$ 的定义使第一项是 $E_\pi\sum_j U_j(D_jg)x_j$。第二项按[双后验 (1)](metric.md)为 $E_\pi\sum_j (D_jg)Z_j$，其中 $Z_j$ 满足
$$
         E_\pi[a Z_j]=\sum_k\mathcal B_{jk}(a(\eta)x_k(\zeta))
$$
对有界 $a$ 成立。这些配对同样适用于所取 $f$，见[标定稿首节](calibration.md)的柱逼近。记 $Y_j=U_j x_j-Z_j$。将双后验测度按第一份记录 $\eta$ 分解，并用 $R_{jk}$ 及 Cauchy，可得
$$
 \begin{split}
   |Y_j(\eta)|^2 &\le U_j(\eta)\,P_j(\eta),\\
   E_\pi[a P_j]&=\sum_k\mathcal B_{jk}\!\left(
      a(\eta)\left|\sqrt{R_{jk}}x_j(\eta)
                        -x_k(\zeta)/\sqrt{R_{jk}}\right|^2\right).
 \end{split}
$$
其中 $P_j$ 为非负密度。按[平方差 (6)](metric.md)与[标定 (1)](calibration.md)，$\sum E P_j=2\mathcal Q(f)\le C R^{-1-\delta}$。在 $U_j\le R^{\delta/2}$ 上已经足够。

在补集上，任给 $M<\infty$，有 $\|U_j\mathbf1_{U_j>R^{\delta/2}}\|_{L^2(\pi)}\le C_M R^{-M}$，由全部矩。还有 $\sum_j\|P_j\|_2\le C$。核对后一估计。在每个时间 $s$ 下恢复前层 $\xi$、两份记录和披露历史，按条件 Jensen 及 Hölder 对密度作上盖。使用 $\|x_k\|_\infty\le C d_k^{-p}$，$R_{jk}$ 及倒数的条件矩根分别由 $C r_{kj}(\xi), C r_{jk}(\xi)$ 上盖。与两份核相乘，按[双后验 (4)](metric.md)，每项的二次范数至多
$$
                 C e^{-2s} H_{ij}H_{ik}(d_j^{-2p}+d_k^{-2p}).
$$
两个方向都用 $K_0^\xi(i,j) K_0^\xi(i,k)r_{kj}^{\pm1}\le C H_{ij}H_{ik}$。三站和与时间积分一致有界。故 $\sum E|Y_j|^2\le C R^{-1-\delta/2}$，由 $a_j$ 的正下界即得 (2)。最后按[统一热浴稿](spin.md)的柱核扩至整个型域。此处没有假定 $g$ 在特殊权的型域。

## 保存的一份配对

以下 $\mathcal H$ 为原格梯度热算子。对固定 $s\ge0$，$g$ 取满足 $\|g\|_2+\sqrt{R\mathcal E(g)}\le1$ 的任意向量。由 (2) 及[精确交织 (3)](spin.md)，
$$
 \left\langle\sqrt R\, Dg,\,
                  e^{-s\mathcal H}\sqrt R\, V D f\right\rangle
            = R\langle g,B f\rangle +o_s(1) .                    \tag{3}
$$
确实将热半群移到第一侧就能用 $e^{-sL}g$ 代入 (2)。$\|B f\|_2\le C/R$，因为 $f$ 由更低的一张正高度面的有界读数经至少 $c' R$ 步 $T$ 得到，使用 $T$ 的正压缩谱。再用 $\|e^{-sL}g-g\|_2\le\sqrt{s\mathcal E(g)}$，即得 (3)，误差对 $g$ 一致。

取 $g=f$ 时，同一论证适用，因为 (2) 前的梯度上盖给 $R\mathcal E(f)\le C$。于是[环境极限 (6)](environment.md)及混合内积收敛给
$$
     d_R \langle 1,e^{-s\widehat{\mathcal H}}V\rangle_{\widehat\gamma}
                    =R\mathcal D(f)+o_s(1),\qquad
           d_R=R\sum_i E_\pi x_i^2 .
$$
用 $s=0$ 相减，再选 $d_R$ 有正下盖的磁点测试序列，得到
$$
          \langle 1,e^{-s\widehat{\mathcal H}}V\rangle_{\widehat\gamma}
              =\langle1,V\rangle_{\widehat\gamma}=u_2>0
                            \qquad(s\ge0).
$$
末个等号用 $\rho_{2,0}$ 给定其余站后条件率仍与 $\pi$ 相同。令 $s\to\infty$，按非负自伴谱，$\langle1,\Pi V\rangle=u_2$。故 $W=\Pi1\ne0$。由[环境稿末节](environment.md)至多一维及正性，$W>0$ 几乎处处，$\Pi V=\gamma_* W$。尤其
$$
   R\mathcal D(f)=u_2 d_R+o(1),\qquad
             \lim_{s\to\infty}\limsup_R
      \left\|e^{-s\mathcal H}\sqrt R (V-\gamma_*)D f\right\|=0 .
                                                                    \tag{4}
$$
第二式先对每个固定 $s$ 使用环境极限，再取环境算子的谱极限。既未假设环境有谱隙，也未交换两个未受控的极限。

## 预解式

记 $C_R=\gamma_* R L/2$，$B_R=R B/2$。固定 $\lambda>0$，有
$$
       \|(\lambda+C_R)^{-1}(\lambda+B_R) f_R-f_R\|_2\to0.         \tag{5}
$$
对 $\widetilde f_R=e^{-sL}f_R$，由 (3)、(4) 与精确交织，
$$
 \lim_{s\to\infty}\limsup_R
 \sup_{\|g\|+\sqrt{R\mathcal E(g)}\le1}
 \left|\lambda\langle g,\widetilde f_R-f_R\rangle
     +\frac{\gamma_*R}{2}\langle Dg,D\widetilde f_R\rangle
                            -\langle g,B_R f_R\rangle\right|=0 .
$$
其中 $\|\widetilde f_R-f_R\|\le C\sqrt{s/R}$。取 $g$ 为相应预解方程解与 $\widetilde f_R$ 的差，按测试球归一。由 $\lambda\|\cdot\|^2+\gamma_*R\mathcal E(\cdot)/2$ 的强制性，该差在此范数中依上述顺序趋零。这证明 (5)。

现在 $F$ 是 (1) 的任意零层读数，取 $h=\lceil\alpha R\rceil$，$\alpha>0$ 固定，$G=T^h F$。$(\lambda+B_R)^{-1}G$ 是 $T^{h+2k}F$ 的非负加权和，系数来自
$$
            (\lambda+B_R)^{-1}
          =\frac1{\lambda+R/2}\sum_{k\ge0}
                     \left(\frac{R}{2\lambda+R}\right)^k T^{2k}.
$$
权和为 $1/\lambda$。(5) 对所有这些预测有一致误差，因为推导只要求最低高度、水平宽度和读数上界。若一致性失败可取一条违例的读数序列，和 (5) 矛盾。故
$$
       \|[(\lambda+C_R)^{-1}-(\lambda+B_R)^{-1}]G\|_2\to0 .
$$
去掉 $T^h$ 时用 $\mathcal D\le C\mathcal E$，见 t15j [完整平面比较 (1)](../../20261211-ising-c4-05/layer.md)。按[特殊权热浴稿](heat.md)的相同谱估计，
$$
      \|(I-T^h)(\lambda+C_R)^{-1}\|_{2\to2}
       +\|(I-T^h)(\lambda+B_R)^{-1}\|_{2\to2}
                             \le C_\lambda\sqrt{h/R}.
$$
先令 $R\to\infty$ 再令 $\alpha\downarrow0$ 即给 (1) 测试类上的一致预解式比较。

最后在 $[0,\infty]$ 上将 $e^{-t x}$ 一致逼近为有限个 $(\lambda+x)^{-1}$ 的线性组合，$t>0$。确实先以 $(1+x)^{-1}$ 中无常数项的多项式逼近，幂次由关于 $\lambda$ 的差商一致逼近。时间在正紧区间时用有限网格以及热函数在 $t$ 上的一致 Lipschitz 界。$e^{-t B_R}$ 与 $T^{\lfloor tR\rfloor}$ 在算子范数中的差为 $O_{t_0}(R^{-1})$，见[特殊权比较末段](heat.md)。得 (1)。

## 真实梯度的短程修正

若 $F_R$ 为 (1) 的测试，$t>0$ 固定，记
$$
          f_R=T^{\lfloor tR\rfloor}F_R,\qquad
          g_R=e^{-t C_R}F_R .
$$
采用以此 $f_R$ 定义的环境嵌入，有
$$
                 \boxed{\quad \sqrt R D g_R\to_* W .\quad}        \tag{6}
$$
即用同一份 $W$ 的连续环境逼近作为乘子，乘上对应真实物理预测的梯度，可以在缩放的 $\mathscr G$ 范数中近似统一热浴梯度。

先对谱函数 $x e^{-2tx}$ 用同一预解式逼近。将 $e^{-t B_R}$ 换成 $T^{\lfloor tR\rfloor}$ 时带上 $B_R^{1/2}$ 仍有算子范数小量，直接在[特殊权谱比较](heat.md)中保留半份指数衰减即可。故
$$
    \gamma_* R\mathcal E(g_R)=R\mathcal D(f_R)+o(1)
                                      =u_2 d_R+o(1).
$$
对 $g=g_R$ 使用 (3)，是允许的，因为 $R\mathcal E(g_R)\le C_t$。右边可将 $g_R$ 换回 $f_R$，由 (1) 及 $\|B f_R\|=O(1/R)$。于是
$$
   \langle\sqrt R Dg_R,e^{-s\mathcal H}\sqrt R V D f_R\rangle
                                        =u_2 d_R+o_s(1).
$$
比较 $\sqrt R Dg_R$ 和 $\gamma_*^{-1} e^{-s\mathcal H}\sqrt R V D f_R$ 的差平方，先令 $R\to\infty$ 再令 $s\to\infty$。第二向量的平方范数为 $\gamma_*^{-2}d_R\|e^{-s\widehat{\mathcal H}}V\|^2+o_s(1)$，它趋近 $d_R\|W\|^2$。三项恰好相消。结合固定时间环境极限，即得 (6)。

(1) 与 (6) 没有排除统一热浴自身可能出现多条磁场切线。这里给出的是两种演化在全部放大尺度上的匹配。

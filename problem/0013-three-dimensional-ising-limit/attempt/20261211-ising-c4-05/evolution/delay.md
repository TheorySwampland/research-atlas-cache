# 有界密度部分与可增长的光向余量

**ising-c4-05 子研究，Lacia 的条件证明。** 使用[实空间穿片 (1)–(6)](tomita.md)、[单侧势残差 (3)–(7)](sparse.md)、[楔对偶 (1)–(3)](../../20261211-ising-kac-fold/modular/wedge.md)及其输入。仍按同一实际切线上的候选证明。这里允许位置概率有一份满支撑的有界密度，不要求它连续。

## 结论

在光面共同谱上，考虑内部概率满足
$$
  \mu(dz)=m(z)\,dz+\mu_{\rm s}(dz),\qquad
  \|m\|_\infty\le K,\qquad
  |(\operatorname{supp}\mu_{\rm s})^{+r}|\le K r^\theta
                  \quad (0<r\le1)                                  \tag{1}
$$
的事件。$\theta\in(0,1]$，$K<\infty$。$\mu_{\rm s}$ 允许为零。令 $\mathcal H_{\rm mix}$ 为对所有正有理 $\theta$ 及正整数 $K$ 取并所给的谱空间，真空可以补入。沿用 $J_t=D A^{-1/2}B_t^*$，$1<p<3/2$ 为可取的严格壁臂幂。则
$$
 \boxed{\quad
    \left\|\mathbf1_{\{|x|>d\}} J_t\psi\right\|\longrightarrow0 ,
      \quad d=\frac{\sqrt t}{(\log(1/t))^\nu},\qquad
      0<\nu<\frac p{2(2-p)},\qquad \psi\in\mathcal H_{\rm mix}.
       \quad}                                                       \tag{2}
$$
允许的 $\nu$ 包括 $1/2$。若没有有界密度部分，则[稀疏稿 (1)](sparse.md)中的严格幂更强。(1) 中常数可逐谱样本改变，不要求其有矩。若整个 $\mu$ 绝对连续但密度无界，本页尚不适用。

## 在模图上迟移

记 $B$ 为 $v$ 坐标按 $e^\alpha$ 倍放大的推进生成元，使 $e^{i\alpha B} b e^{-i\alpha B}=e^\alpha b$。$S=\mathcal J e^{-\pi B}$ 是右楔的 Tomita 算子。令 $P_*$ 表 (1) 的谱投影。可通过对称微分选取联合可测的 $m$，从概率减去相应绝对连续部分再用[支撑事件](tomita.md#只涉及位置支撑的版本)的同一写法。由于 (1) 在位置平移下不变，$P_*$ 不依赖 $Y$，且与 $k,b,B,\mathcal J$ 交换。这里 $k$ 是横动量。

取 $\psi\in P_*\mathcal H$ 为紧支于 $0<b<B_0$、关于 $\log b$ 光滑且属 $\operatorname{Dom}k$ 的向量。可在 $k$ 嵌套图上取光滑，输入在该谱片真空外稠密。对 $l\to\infty$ 和固定 $C_0>B_0+1$，置
$$
      \xi_l=\mathbf1_{\{B\ge-C_0l\}}e^{-il b}\psi,\qquad
      \psi_l=e^{il b}\xi_l .
$$
则
$$
  \boxed{\begin{aligned}
    &\|\psi_l-\psi\|\longrightarrow0,\qquad
       \xi_l,\psi_l\in P_*\operatorname{Dom}S,\\
    &\|(1+|k|)\psi_l\|\le\|(1+|k|)\psi\|,\qquad
       \|(1+|k|)S\psi_l\|\le e^{\pi C_0l}\|(1+|k|)\psi\|.
  \end{aligned}}                                                    \tag{3}
$$
确实在 $b$ 的光面表示上，令 $u=\log b$，则 $B=-i\partial_u$。把 $\xi_l$ 丢掉的频率记为 $\omega<-C_0 l$，Fourier 积分的相位为 $-l e^u-\omega u$，一阶导数下盖为 $c(|\omega|+l)$，所有更高导数在支撑内至多 $C l$。对光滑紧支输入反复分部，丢掉的二次范数趋零。$e^{il b}$ 是向右楔内移，$S e^{il b}\xi_l=e^{il b}S\xi_l$，因此 (3) 余项由谱截断、模共轭保持 $|k|$ 以及推进与 $k$ 交换即得。这里不要求非零光动量紧带向量本身属于模图域。

## 在真实面乘子上计费

令
$$
            W=c\sqrt{t\log(1/t)},\qquad
            l=C_1 K W^2/t .
$$
$C_1$ 是足够大的固定几何常数，$c>0$ 随后取小。取[稀疏稿 (3)–(4)](sparse.md)每一份面乘子，按其上盖归一为 $F$，令 $X=B_t F B_t^*$。对 $s\le W$ 使用[实空间截断 (2)](tomita.md)的 $g_{s,W,q},P,Z$。在所选谱片，均匀有
$$
       \int g_{s,W,q}(Y+z)\,m(z)\,dz
           \le K\|g\|_1\,s^{3/2}W^{1/2}/t\le l/2 .
$$
故 $1-P$ 要求 $Y$ 落在 $q-\operatorname{supp}\mu_{\rm s}$ 的 $2D\sqrt{sW}$ 邻域上。对 $\psi_l$ 和 $S\psi_l$ 用[实空间稿 (6)](tomita.md)的同一横向 Sobolev 界，结合 (3)，得到
$$
      \|(1-P)\psi_l\|+\|(1-P)S\psi_l\|
                        \le C e^{\pi C_0l}(sW)^{\theta/4}.
$$
与固定左楔光滑 $C$ 配对，实空间稿 (3)–(4) 给
$$
        |\langle B_t[F,C_t]\Omega,Z\psi_l\rangle|
                  \le C_{C,\psi}e^{\pi C_0l}(sW)^{\theta/4}.
$$
$s>W$ 时只用 $C_{C,\psi}$，因为外部直接取二次范数，无需 Tomita 图。

按[稀疏稿 (6)–(7)](sparse.md#取幂次和回到正位置型)逐项相加，有
$$
       \tau|\langle B_t L_{f_t} B_t^* C\Omega,Z\psi_l\rangle|
         \le C_{C,\psi} t d^{-2}
               [e^{\pi C_0l}(dW)^{\theta/4}+(d/W)^p] .
$$
取 $c$ 充分小，使 $\pi C_0 C_1 K c^2<\theta/8$，第一项趋零，第二项至多常数乘 $(\log(1/t))^{(2-p)\nu-p/2}$，亦趋零。因 $Z$ 是同一光向平移，$Z\psi_l\to\psi$，左槽仍有统一二次上盖。取固定向量极限后，沿稀疏稿同一图稠密性及正性步骤，得到 (2) 在正半面上的断言。负半面按模共轭交换两楔，在相同 $P_*$ 谱片上重作即可。最后取递增的事件并及收缩性即得全部所列输入。

**界限。** (2) 依赖 (1) 对所有足够小的 $r$ 均有共同常数。仅有 Lebesgue 微分定理时，(3) 中的模图代价会放大异常集合上的误差。

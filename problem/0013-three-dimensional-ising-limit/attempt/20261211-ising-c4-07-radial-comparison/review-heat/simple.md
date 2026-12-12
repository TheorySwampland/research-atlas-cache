# 二次速率第一非真空本征空间单重

采用[第一谱点](ground.md)、[加权边配对 (1)–(4)](edge.md)、[对易指标 (1)](scalar.md)及各自工作稿输入。固定切线，$B=D^*cD$ 取 $c(y)=1+|y|^2$ 的最大加权域，$\lambda=\lambda_X$，$P_\lambda$ 为其谱投影。以下尚待独立复核。

**候选结论。** $P_\lambda$ 秩一。取[第一谱点稿](ground.md)的正磁窗投影 $g=P_\lambda h_1$，则 $Dg>0$ 于 $\mu$ 几乎处处。不在此断言 $\lambda$ 与其余谱有正距离。

## 可取的本征函数

若 $f$ 是[递增类](strict.md)中的实读数，$P_\lambda f$ 可用 $e^{t\lambda}e^{-tB}(f-E f)$ 在 $B^{3/2}$ 图范数下逼近，$t\to\infty$。这是谱函数演算。故 $D P_\lambda f\ge0$。这些投影线性张成在第一本征空间稠密。只需考察其中非零的向量。$h_1$ 也在递增类中，用格上正窗预测及其清洁壳上盖。下文的边计算一律先在原格上做，再按边配对稿先 $R$、后 $N$，随后才送本段的本征逼近时间到无穷。

任取两份测试 $F_j=e^{-s_j B} f_j$，$s_j>0$，$f_j$ 为递增类，$W_j=D F_j$，$j=1,2$。置

$$
              U=W_1+W_2+D e^{-sB}h_1,\qquad s>0.
$$

用相同字母表原格对应边向量，$U>0$ 可按[边稿末段](edge.md)保证，且 $0\le W_j\le U$，在极限中 $U$ 可为零。下文格上 $K$ 是变速边算子，$\mathcal J$ 是其对称非对角边测度。用 $G$ 表一份非零递增本征梯度，格上用上述正半群近似；即在这一串极限下

$$
                      G\ge0,\qquad \|(K-\lambda)G\|_e\longrightarrow0.
$$

也可取两份梯度的和。所有 $U,W_j$ 及它们的 $K$ 像在边二次范数中有界，此界可以依赖固定测试及 $s$。

## 零集的对数截断

写 $T=G/U$，$0<\delta<1/2$。以 $G+\delta U$ 为正参考在[边分部 (2)](edge.md)中取测试 $U$。由 $a/a'+a'/a-2\ge|\log(a/a')|^2$ 得

$$
 \begin{split}
   \tfrac12\iint U U'
            |\log(T+\delta)-\log(T'+\delta)|^2\,d\mathcal J
       &\le (K U,U)_e-
             \left(K(G+\delta U),\frac{U^2}{G+\delta U}\right)_e\\
       &\le 2\|K U\|_e\|U\|_e
                    +\delta^{-1}\|(K-\lambda)G\|_e\|U\|_e .
 \end{split}                                                       \tag{1}
$$

最后一项在固定 $\delta$ 的极限为零。置

$$
         l_\delta(T)=\min\!\left(1,\frac{\log(1+T/\delta)}
                                              {\log(1/\delta)}\right).
$$

则 $\psi=l_\delta(T)$ 满足 $0\le\psi\le1$，并有

$$
       \lim_{\delta\downarrow0}\limsup
                   \iint U U'|\psi-\psi'|^2\,d\mathcal J=0 .        \tag{2}
$$

这里 $\limsup$ 是固定 $\delta$ 下前述次序的各上极限。先取换站的互隔位置掩膜，用[边稿 (3)](edge.md)及 Fatou，得到真面上

$$
   E\iint\omega(y,z)c(y)c(z) k(y,z)U(y)U(z)
       |\mathbf1_{\{G(y)>0\}}-\mathbf1_{\{G(z)>0\}}|^2\,M(dy)M(dz)=0 .
                                                                    \tag{3}
$$

确实固定 $\delta$ 时 $U U'|\psi-\psi'|^2$ 在每一槽正一次齐次，连续延至 $U U'=0$ 时取零。极限在 $U>0$ 时才需辨认 $\psi$。取 $s\downarrow0$ 的子列使 $D e^{-sB}h_1\to1$ 在 $\mu$ 下几乎处处，因 $h_1$ 在 $B$ 型域。用两点边际的绝对连续性再传 (3)。穷尽所有互异点对，因 $k>0$，$M$ 无原子且非零，故 $\mathbf1_{\{G>0\}}$ 仅为面记录的一个指标，记为 $\chi(\xi)$。

## 给出对易性

只要一份有界比值 $\psi$ 满足 (2)，就能用它作下述反对称测试。记 $r_j=W_j/U$，由[边分部 (2)](edge.md)，

$$
        \tfrac12\iint UU'|r_j-r_j'|^2\,d\mathcal J
            \le \|K W_j\|_e\|W_j\|_e+\|K U\|_e\|U\|_e .
$$

而

$$
 \begin{split}
  |(K W_1,\psi W_2)_e-(\psi W_1,K W_2)_e|
      \le\tfrac12\iint UU'|\psi-\psi'|
              \left(|r_1-r_1'|+|r_2-r_2'|\right)\,d\mathcal J .
 \end{split}                                                       \tag{4}
$$

将两个对称配对相减，对角项消失，余下 $r_1 r_2'-r_1' r_2$ 的绝对值由括号内的和上盖。所用的 $\psi W_j$ 在型域，因固定 $\delta$ 后它们在锥 $0\le W_j\le U$、$G\ge0$ 上是 Lipschitz 一次齐次函数。特别 $l_\delta(T)$ 在 $T\ge1$ 上恒一，$U=0$ 时乘积连续取零。Cauchy 与 (2) 使 (4) 在指定极限消失。

对刚才的 $\psi=l_\delta(T)$，按边稿的内积收敛，左边趋于

$$
         |E[\chi\Gamma(B F_1,F_2)]-E[\chi\Gamma(F_1,B F_2)]| ,
              \qquad\Gamma(u,v)=\int c Du Dv\,dM .
$$

在极限 $U=0$ 的位置有 $W_1=W_2=0$，所以不影响此式。由线性组合和图稠密性，得到[对易指标 (1)](scalar.md)的全部测试。图稠密性可先在每个固定正时间对输入作二次逼近，再在 $B^{3/2}$ 域送时间到零。故 $\chi$ 为常数。$G$ 非零，于是 $G>0$ 在 $\mu$ 下几乎处处。

## 比值

现在取两枚非零递增投影 $g_1,g_2$，记

$$
              G=Dg_1+Dg_2,\qquad V=Dg_1-Dg_2,\qquad r=V/G .
$$

格近似也同时取和与差，故 $|V|\le G$。比在两者均零处取零。边分部给

$$
                  \limsup\iint GG'|r-r'|^2d\mathcal J=0 .        \tag{5}
$$

确实右端对应 $2(K V,V)_e-2(K G,V^2/G)_e$，由两份 $(K-\lambda)$ 余项而消失。若格上 $G$ 可取零，先用 $G+\epsilon U$ 在固定格上计算，再用 Fatou，$V^2/G$ 在零点取零；因 $|V|\le G$，所需型域和极限均成立。对有界 Lipschitz 实函数 $b$ 取 $\psi=l_\delta(T)b(r)$。它也满足 (2)。具体将两端差拆成截断差及 $\min(l_\delta(T),l_\delta(T'))$ 乘 $b$ 差，后一项的平方乘 $UU'$ 至多 $C_\delta G G'|r-r'|^2$，用 (5) 先送格及本征逼近极限。乘上 $W_j$ 后仍为 Lipschitz，因为 $l_\delta(T)\le C_\delta T$ 可吸收 $G$ 分母，$l_\delta(T)$ 在大比值恒定。固定 $\delta$ 的换站测试也在两槽分别一次齐次且连续。

如 (3) 得 $b(r)$ 在位置上恒定，因为 $G>0$ 几乎处处，仍用 $s\downarrow0$ 保证附加测试 $U$ 的支撑。取 $b$ 在 $[-1,1]$ 上为恒等，即得 $r=r(\xi)$。由 (4) 得所有 $b(r)$ 满足对易式。以有界 Lipschitz 函数趋于 $\mathbf1_{r>a}$，对每个有理 $a$ 应用[记录指标引理](scalar.md)，于是 $r$ 为确定常数。故 $Dg_1,Dg_2$ 成比例，$B$ 的常数核及中心化给 $g_1,g_2$ 成比例。由最初的稠密性即证候选结论。

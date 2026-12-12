# 只改桥的第二边际

采用[面上首项](response.md)的候选前件和符号。以下所有 $O(\cdot)$ 先在每个固定的 $s,r>0$ 对 $n\to\infty$ 取上极限，再给小 $s,r$ 的一致界。等价地，可沿任意 $s,r\downarrow0$ 选充分细的格表，逼近各所需上、下极限。这里 $r=1/\lambda$。不要求已知每组固定 $s,r$ 的极限。

仍记 $P,Q$ 为加噪边际 $\mathsf P,\mathsf Q$ 的协方差，$L>0$ 为同协方差高斯桥的导数
$$
                    LPL+rL=Q,\qquad m(u)=E_\pi[V\mid U=u].
$$
在另一个参考耦合 $\pi_0$ 中，第一边仍为真实 $U$，第二边记为 $V_0$，条件律取
$$
              V_0\mid U\sim\mathcal N(LU,rL),\quad
              \mathsf Q_0=\mathcal L(V_0).
$$
两个联合密度的接触项都是 $r^{-1}u\cdot v$，且 $\mathsf Q_0$ 恰有协方差 $Q$。

设两条实际切线不同，$k$ 为首个面矩差阶数，记 $x=P^{-1/2}U$，$v=m(U)-LU$。为区分由高斯线性解负责的二点项，设
$$
 h=I_k(M)/k!\quad(k\ge4),\qquad h=0\quad(k=2).
$$
定义 $\rho_0=\mathcal N(m(U),rL)$。本稿的估计为
$$
\boxed{\begin{aligned}
 D(\pi\Vert\pi_0)&\le C(s^{2k}/r+r s^8) &&(s,r\text{ 充分小}),\\
 E\|s^{-k}v-\nabla(h/k)(x)\|^2
  +\frac r{s^{2k}} E D(\pi(V\mid U)\Vert\rho_0)&\le C_T s^{1/2}
                         &&(r\le T s^{2k}).
\end{aligned}}                                                       \tag{1}
$$
任意固定 $T<\infty$ 可用。$k=2$ 时第一行实际有 $C s^8/r$。另由[曲率 (4)](../transport/score.md)，$V$ 给定 $U$ 的协方差算子范数总不超过 $C r$。这最后一项在 $r/s^{2k}\to0$ 时仍可逐方向使用，即使 (1) 的条件熵本身不小。

## 一个有限维比较

任取光滑度足够或双 Lipschitz 的映射 $F=\operatorname{id}+d$ 把 $\mathsf Q_0$ 推到 $\mathsf Q$，下式取定向保持的双 Lipschitz 映射即可。正核桥在给定两边际下极小化相对于 $\pi_0$ 的熵。用 $(U,F(V_0))$ 作竞争者，
$$
 \begin{aligned}
 \frac1{2r} E\langle v,L^{-1}v\rangle+
                     E D(\pi(V\mid U)\Vert\rho_0)
 &=D(\pi\Vert\pi_0)\\
 &\le E_{\mathsf Q_0}\left[
     \frac{\langle d,L^{-1}d\rangle}{2r}
               +\operatorname{tr} Dd-\log\det(I+Dd)\right].
 \end{aligned}                                                       \tag{2}
$$
左侧是同协方差的两高斯中心之差。右侧先给定 $U$，对 $\mathcal N(LU,rL)$ 用换元公式。交叉项对 $V_0$ 作条件高斯分部积分恰得 $\operatorname{tr}Dd$。相对熵的极小化亦可把 $\log(d\pi/d\pi_0)$ 展开成两个单边势而直接验证。势的二次增长由[条件曲率 (4)](../transport/score.md)和本稿的高斯式保证。

取 $F$ 为通常的二次最优映射。$\mathsf Q,\mathsf Q_0$ 对 Lebesgue 的负对数密度 Hessian 均为 $I+O_{\rm op}(s^2+r)$。确实 $P,Q=I+O_{\rm op}(s^2)$，$L=I+O_{\rm op}(s^2+r)$，故 $LU$ 已有这条界。再加协方差 $rL$ 的高斯时，Hessian 为
$$
     (rL)^{-1}-(rL)^{-1}\operatorname{Cov}(LU\mid V_0)(rL)^{-1}.
$$
后验负对数 Hessian 在 $b_\pm I+(rL)^{-1}$ 之间，$b_\pm=1\pm C(s^2+r)$。用 Brascamp–Lieb 与条件分数的 Cramér–Rao 夹住协方差，得到上式在 $(b_\pm^{-1}I+rL)^{-1}$ 之间。由[固定网格极限的谱界](../transport/response.md#固定网格的条件互信息极限)同一证明，$F$ 双 Lipschitz，$DF$ 对称、谱在 $1+O(s^2+r)$ 内。此处两份密度仍为非退化有限高斯混合。原曲率证明若两边 Hessian 在 $[b_-,b_+]$，对辅助桥的上界与下界分别取 $M\le\lambda'/(b_-+\lambda' m)$ 和 $m\ge\lambda'/(b_++\lambda'M)$，再令 $\lambda'\to\infty$ 即可。于是
$$
 D(\mathsf Q\Vert\mathsf Q_0)=
   (\tfrac12+O(s^2+r))E_{\mathsf Q_0}
                           (\|d\|^2+\|Dd\|_{\rm HS}^2).              \tag{3}
$$
这是[面上首项稿](response.md)的相同换元和分部积分。

## 白化密度的定量项

记 $p,q,q_0$ 分别为 $x,y=Q^{-1/2}V,y_0=Q^{-1/2}V_0$ 相对标准高斯 $\gamma$ 的密度。条件 $y_0\mid x$ 的均值为 $C x$，$C=Q^{-1/2}LP^{1/2}$，协方差为 $I-CC^*$。因此 $q_0$ 的第 $j$ 阶高斯混沌张量是 $p$ 相应张量乘 $C^{\otimes j}$。这可直接对 Wick 生成函数作条件期望。$\|C\|\le1$，且若 $k\ge4$，则
$$
       \limsup_n\|C-I\|_{\rm op}\le C' r,
       \qquad
       \limsup_n\|L_{AB}\|_{\rm HS}\le C'r s^2.
$$
二式只须两份二点有同一极限，见[同律稿](equal.md)。一般 $k=2$ 时仍有 $\|C-I\|_{\rm op}=O(s^2+r)$，$\|L_{AB}\|_{\rm HS}=O(s^2)$，用[Fisher 稿 (8)](../transport/fisher.md)。

由[面上首项的混沌估计](response.md#线性校正)，在任意固定有限 $L^p(\gamma)$ 中，$p-1,q-1,q_0-1$ 均为 $O(s^4)$，它们的高斯梯度在相应 Hilbert 值范数中亦如此。梯度估计对每阶多付 $\sqrt j$，用等距与超收缩，仍有几何尾。三份密度都有任一事先固定次数的负矩，$q_0$ 还可直接对高斯条件期望用 Jensen。偶次展开、前 $k-1$ 阶共同的极限及 $\|C^{\otimes j}-I\|\le j\|C-I\|$ 给
$$
 q-q_0=
 \begin{cases}
       s^k h+O(s^{k+2}+r s^4),&k\ge4,\\
       O(s^4),& k=2.
 \end{cases}                                                        \tag{4}
$$
这里上下标 $p$ 作为密度与积分指数的含义按位置区分。所有估计都先对格距取极限上盖，不要求低阶张量有给定的格距收敛率。

由 $D(\mathsf Q\Vert\mathsf Q_0)\le\int(q-q_0)^2/q_0\,d\gamma$，(2)–(4) 得到 (1) 第一行；在 $k=2$ 时也已得第二行。以下 $k\ge4$，$r\le T s^{2k}$。再将熵展开至二次，
$$
          2D(\mathsf Q\Vert\mathsf Q_0)
                   =s^{2k}(\|h\|_2^2+O_T(s^2)).
$$
余项用 $|(1+t)\log(1+t)-t-t^2/2|\le C|t|^3$ 于 $t\ge-1$，及上述固定次矩上盖。

## 对未截断的混沌作测试

下面用一条估计保留幂误差。设 $a,b$ 是两份白化坐标，边际密度有统一二次矩，耦合满足 $E\|a-b\|^2\le C s^{2k}$，$h$ 为固定 $k$ 阶 Wiener 积分。则
$$
      E[h(b)-h(a)]
            =E\langle\nabla h(a),b-a\rangle+O(s^{5k/4}).            \tag{5}
$$
先对有限坐标截断成立。事实上在 $\|a-b\|\le s^{k/4}$ 处，Taylor 各高阶余项用 $C s^{k/4}\|a-b\|$ 乘二阶到 $k$ 阶导数的 Hilbert 范数支付，期望用 Cauchy。坏集概率至多 $C s^{3k/2}$。两个函数值用六次矩，一阶项用差向量的二次矩及梯度的高矩，均为 $O(s^{5k/4})$。常数只付混沌核范数，由固定阶超收缩逐坐标求平方和即可，故可取极限得到 (5)。补纯噪声时两边共享额外坐标。

令 $\bar d(y_0)=Q^{-1/2}d(Q^{1/2}y_0)$，$g=h/k$。由 (3)，$E\|\bar d\|^2=O(s^{2k})$，故 (4)–(5) 给
$$
 E\langle s^{-k}\bar d,\nabla h(y_0)\rangle
                                  =\|h\|_2^2+O_T(s).
$$
分部积分且用 $-\mathcal Lg=h$，左边与
$$
 E\left[\langle s^{-k}\bar d,\nabla g\rangle+
                      \langle s^{-k}D\bar d,\nabla^2 g\rangle_{\rm HS}\right]
$$
只差 $O_T(s^4)$，因 $\nabla\log q_0$ 在 $q_0\gamma$ 下的四次范数为 $O(s^4)$，用 (4) 前的梯度和负矩界。先对有限坐标截断再取极限即可。由 (3) 和 $Q=I+O_{\rm op}(s^2)$，$s^{-k}(\bar d,D\bar d)$ 的平方范数均值为 $\|h\|_2^2+O_T(s^2)$。$(\nabla g,\nabla^2g)$ 在 $q_0\gamma$ 下的平方范数均值为 $\|h\|_2^2+O(s^4)$。故两向量的二次均值差平方为 $O_T(s)$，特别
$$
          E\|d\|^2/s^{2k}=\|\nabla g\|_{L^2(\gamma;H)}^2
                       +O_T(s^{1/2})=\|h\|_2^2/k+O_T(s^{1/2}).      \tag{6}
$$
(2) 中不能直接把 $D(\mathsf Q\Vert\mathsf Q_0)$ 的全部二阶费用代入位移项，(6) 取出其中 $1/k$ 的部分。

## 真实条件均值

给定 $U$ 后，按末节的直接构造耦合 $V_0,V$，条件均方距离至多为对应条件熵的 $2r\|L\|$ 倍。由 (2) 的上盖，所得耦合满足 $E\|y-y_0\|^2\le C_T s^{2k}$。

对 $y_0,y$ 用 (5)，再把 $\nabla h(y_0)$ 换成 $\nabla h(x)$。后一步的二次范数误差为 $O(\sqrt r)$，先在标准高斯输入下用 $C$ 的联合高斯核和固定阶 Wiener 等距，再由超收缩与 $p$ 的二次矩换律。由 (4) 及 $Q^{-1/2}=I+O_{\rm op}(s^2)$ 得
$$
       E\langle v/s^k,\nabla g(x)\rangle
                    =\|h\|_2^2/k+O_T(s).
$$
用 (2)、(6) 及 $L^{-1}=I+O_{\rm op}(s^2)$，
$$
 E\|v/s^k\|^2+2r s^{-2k} E D(\pi(V\mid U)\Vert \rho_0)
                     \le \|h\|_2^2/k+O_T(s^{1/2}) .
$$
$\nabla g(x)$ 的平方范数均值是 $\|h\|_2^2/k+O(s^4)$，相减即得 (1)。

### 条件高斯耦合的直接构造

为免对条件密度的桥再作一次存在性假定，以上对 $V_0,V$ 只需下面的有限维构造。仿射换元使 $V_0$ 为标准高斯后，逐坐标用标准高斯分位点产生目标条件分布，给定此前目标坐标依次生成。所有逆分位点依赖参数可测。实线上，单调映射 $T$ 把标准高斯 $Z$ 送到一份有正密度、两侧曲率界的律。由分部积分，
$$
  D(T_\#\gamma\Vert\gamma)
     = E[\tfrac12(T(Z)-Z)^2+T'(Z)-1-\log T'(Z)]
       \ge E(T(Z)-Z)^2/2 .
$$
这些一维条件边际有高斯双向尾界，因为固定前面坐标后，完整的密度有两侧正曲率界，积分掉最后的坐标保留相应的高斯包络。故 $T$ 至多线性增长，分部积分在有限区间后取极限；$\log T'$ 由两密度的对数差可积。按熵的链式法则逐坐标相加，换回协方差 $rL$，就给出所需可测耦合。此构造已足够证明 (1)，不需在条件律本身上引用最优映射的存在性。

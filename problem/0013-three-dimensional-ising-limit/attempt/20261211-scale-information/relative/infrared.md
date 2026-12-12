# 局部自旋读数的精确远距上盖

ising-04，Lacia。这里将 [t16y 的谱变换与角带计数 (4)–(6)](../../20261211-scale-rigidity/mirror/boost.md#从欧氏旋转直接得到实谱上的变换) 用在另一端，固定局部读数的半径，估计低能谱。只需平稳、欧氏不变和反射正，不用尺度律、稠密磁插入或壳分隔。应用是 [应力迹](trace.md) 里的三维临界 Ising 双层输入 $Q$。

## 命题

设 $\mathcal Q$ 为 $\mathbb R^3$ 上实广义场的概率律，允许有限多分量，满足上述三项假设。令 $F(z)$ 为中心在 $z$、半径 $R>0$ 球内同一读数沿平移得到的一族实向量，按 $O(3)$ 自旋 $\ell\ge1$ 的某个实正交不可约表示 $D$ 变换。取
$$
      M=\|F(0)\|_{L^2(\mathcal Q)},\qquad
      C(x)=E_{\mathcal Q}F(0)F(x)^\top .
$$
则 $E_{\mathcal Q}F=0$，且
$$
          \boxed{\qquad
               \|C(x)\|\le C_\ell M^2(1+|x|/R)^{-2\ell-1}.
                \qquad}                                             \tag{1}
$$
$D$ 允许两种中心反演符号。如 $F$ 只有二次可积，而在半径 $R\ge1$ 的球中有任意次 $O_N(R^{-N})$ 的二次范数局部逼近，仍有 $\|C(x)\|\le C_F(1+|x|)^{-2\ell-1}$。这种读数以下称为可快速局部化。两种可快速局部化的读数 $F,G$ 自旋分别为 $\ell,k\ge1$ 时，混合二点为 $O_{F,G}((1+|x|)^{-\ell-k-1})$。不要求来自同一表示。

## 低能质量

记 $x=(u,y)$，$u$ 为时间，$y\in\mathbb R^2$。$\theta$ 反射时间，$J=D(\theta)$。在 $u>2R$ 有正半定 Hermite 矩阵测度表示
$$
        J C(u,y)=\int_{a\ge|p|}e^{-ua+i p\cdot y}\,d\mu(a,p).       \tag{2}
$$
确实由 [局部转动稿](../cone.md) 的反射空间平移谱，先将 $F$ 移到时间 $s>R$，乘其联合谱测度以 $e^{2sa}$。不同 $s$ 由时间平移半群相容。由 $C(3R,0)$ 的界有
$$
                   \int e^{-3Ra}\operatorname{tr}d\mu\le C_\ell M^2.
                                                                    \tag{3}
$$
取 $u,y_1$ 平面上的旋转，$A$ 为 $D$ 上相应的实反对称生成元，$B=iA$。用
$$
 \Lambda_v(a,p_1,p_2)=(a\cosh v+p_1\sinh v,\ p_1\cosh v+a\sinh v,\ p_2).
$$
则对每个有界 Borel 集 $K$，
$$
                    \mu(\Lambda_v K)=e^{vB}\mu(K)e^{vB}.             \tag{4}
$$
本处 (2) 只在 $u>2R$ 成立，仍可用 [谱变换 (5)–(6)](../../20261211-scale-rigidity/mirror/boost.md#从欧氏旋转直接得到实谱上的变换)。具体地，$C(gx)=D(g)C(x)D(g)^\top$ 给出
$$
     (u\partial_{y_1}-y_1\partial_u)JC=-A JC-JC A .
$$
先在此开半空间作分布微分，取 $y$ 的 Fourier 变换及紧支动量测试，按 (2) 在 $\operatorname{Re}u>2R$ 解析延拓。在固定实部大于 $3R$ 上对虚部作 Fourier 反演，得
$$
                (p_1\partial_a+a\partial_{p_1})\mu=B\mu+\mu B
$$
作为整个实空间上的分布，含 $a=0$，因为固定实部给的指数因子可在紧集除去。沿实流对紧支测试解矩阵微分方程即得 (4)。空间动量的普通平面旋转按 $D$ 酉共轭。

测度在原点无质量。事实上原点矩阵非负，按 (4) 在 $B$ 的任一非零特征向量上二次型为零。再用空间平面旋转，最高权 $\ell$ 的单位向量 $e$ 的旋转像已张成整个复化表示。可按 [角带稿](../../20261211-scale-rigidity/mirror/boost.md#同一条能量带中的角度计数) 把 $e$ 写成与 $(e_0\pm i e_1)^{\otimes\ell}$ 成正比的对称无迹张量。与所有旋转像正交的调和齐次多项式在复二次锥上消失，故只能为零。

对 $0<\lambda\le 1/R$ 置 $A_\lambda=\{\lambda/2<a\le\lambda\}$。平面旋转平均的 $ee^*$ 因前述张成性质，至少为 $c_\ell I$，故
$$
              e^*\mu(A_\lambda)e\ge c_\ell\operatorname{tr}\mu(A_\lambda).
$$
取 $\epsilon_\ell>0$ 充分小，删去 $a+p_1<\epsilon_\ell\lambda$ 后余下 $K_\lambda$ 仍有
$$
       e^*\mu(K_\lambda)e\ge (c_\ell/2)\operatorname{tr}\mu(A_\lambda).
$$
这是因为 $|p|\le a$，对带内每个 $(a,p)$，该删区在角平均下比例至多 $C\sqrt{\epsilon_\ell}$，而迹测度旋转不变。

取 $e^v=c/(R\lambda)$，$c=c(\ell)$ 充分大。$\Lambda_v K_\lambda$ 位于 $a'\le c/R$，$p'_1\ge c'_\ell e^v\lambda$，$|p'_2|\le\lambda$ 的窄角内，至少有 $c''_\ell e^v$ 个互不交的平面旋转像。每一个的迹质量由 (4) 至少为 $e^{2\ell v} e^*\mu(K_\lambda)e$。以 (3) 上盖总量，得到
$$
                \operatorname{tr}\mu(A_\lambda)
                           \le C_\ell M^2 (R\lambda)^{2\ell+1}.
$$
逐半求和及原点无原子给 $a\le\lambda$ 的同一上盖。代回 (2)，在 $|x|\ge6R$ 用 $a\le 1/R$ 的累积质量界及 (3) 控制余部，再以旋转恢复任意方向，得 (1)。近区直接用 Cauchy。

## 快速局部化

对半径 $2^j$ 的逼近作中心正交群平均，保留协变性且误差不增。取连续两档之差，加上首档，把 $F$ 分为半径 $2^j$ 内的读数 $F_j$，其中 $\|F_j\|_2=O_N(2^{-Nj})$，对任意固定 $N$ 成立。对 $G_k$ 同样处理。若两半径均小于 $|x|/3$，沿两心等距中面作反射 Cauchy。由 (1)，两项配对绝对值至多
$$
   C_{\ell,m}\|F_j\|_2\|G_k\|_2
            (2^j/|x|)^{\ell+1/2}(2^k/|x|)^{m+1/2}
$$
其中 $m$ 为 $G$ 的自旋。其余项按通常 Cauchy 和任意幂尾控制。这给所述界。也可只对一边用 (1)，另一边保留该读数与其反射像的实际配对上盖。

**限制。** 本页没有给自旋零的无条件远距可积性。自旋一的指数三在三维只够得到对数损失。自旋二的指数五则足以直接识别缓变剪切的方差密度。

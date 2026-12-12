# 由核空间控制极点

本节提供与[四次判别式](pencil.md)不同的局部检验。只给充分秩界，不把低秩等同于出现高极点。三价点删去后，记 $B$ 为核心图的接地关联矩阵，$m$ 为其行数，$y$ 为电导变量，$b,c$ 是两个端点的单位力，另一个端点接地。置
\[
 L=B\operatorname{diag}(y)B^t,\qquad
 L' : c^\perp \xrightarrow{L} \mathbb Q^m \longrightarrow \mathbb Q^m/\langle b\rangle.
\]
如[刚性式 (3)](rigidity.md)，不含 $w$ 的分母在电导坐标为
\[
 f=\det L\cdot\det L'=\pm(\det L)^2 P,\qquad P=b^t L^{-1}c .
\]
这仅需两森林公式，不用三点连通性。

## 联合下界

对射影底上某个除子赋值 $v$，在一个单位坐标的图上工作，另添一个独立非零自由尺度，把赋值延拓到仿射锥。对数差异数不变，这样全体 $dy_e$ 构成体积的坐标微分。取赋值环 $\mathcal O$、参数 $t$、剩余域 $\kappa$。所有 $y_e$ 整。对于一个整矩阵 $H$，令
\[
 K_j(H)=\{\bar z:z\in\mathcal O^{\#\mathrm{col}(H)},\ Hz\in t^j\mathcal O^{\#\mathrm{row}(H)}\}\quad(j\ge1).
\]
这是模 $t^j$ 的核在模 $t$ 的像。若 $H$ 方阵且一般可逆，Smith 标准形给出 $v(\det H)=\sum_{j\ge1}\dim K_j(H)$。将 $L'$ 的右核、左核分别视为 $c^\perp,b^\perp$ 中的空间，写
\[
 U_j=B^t K_j(L),\qquad V_j=B^t K_j(L'),\qquad W_j=B^t K_j((L')^t),\qquad
 r_j=\dim U_j,\quad s_j=\dim V_j=\dim W_j .
\]
在 $\kappa^{E(K)}$ 内以 $\star$ 表示逐坐标积的线性张成。则
\[
 A(v)\ \ge\ \sum_{j\ge1}\dim (U_j\star U_j+V_j\star W_j),\qquad
 v(f)=\sum_{j\ge1}(r_j+s_j).
 \tag{1}
\]
若前式右端达到后式右端，则该赋值不是非对数典范的见证。

**证明。** 取光滑赋值模型，在 $t=0$ 一般点用对数余切格。若 $z,u$ 分别为某个整矩阵 $H$ 的第 $j$ 层右、左核提升，则
\[
 u^t(dH)z=u^t d(Hz)-u^t H\, dz
\]
在对数格中至少有阶 $j$。对于 $L,L'$，这些一形式作为 $dy_e$ 的线性组合的系数向量，模 $t$ 后恰给 (1) 中的逐坐标积。层空间逐层嵌套。自最高层向下选取相容的独立基，最后添上适当的 $dy_e$ 得到全部坐标微分的可逆整线性变换。取外积时，层 $j$ 的新基元至少贡献 $j$ 阶，总阶至少为所列维数之和。全局体积在对数格中的阶恰为 $A(v)$，即得 (1)。∎

可用 [Mirandola–Zémor，定理 3.3](https://arxiv.org/pdf/1501.06419#page=7) 的 Kneser 型界
\[
 \dim(S\star T)\ge \dim S+\dim T-\dim\operatorname{Stab}(S\star T).
\]
稳定子是保持乘积空间的逐坐标乘子代数。特别地，若在共同有效支撑上两个乘积都只有标量稳定子，且各输入投影到该支撑未损失维数，则 $r_j\ne s_j$ 时，两乘积的较大者就给出至少 $r_j+s_j$。等维的正层上两空间不同也够。零空间按 (1) 直接计算。需要检查的是**乘积**的稳定子，不能只检查原核。

## 中间矩阵和端点

更一般地，可将任意有限多个常数力空间 $H\subseteq\mathbb Q^m$ 对应的矩形矩阵 $L|_{H^\perp}$ 加入。其两侧核码记为 $R_{H,j},Z_{H,j}$，照常乘 $B^t$。前者在 $U_j$ 内，后者包含 $U_j$，且后者维数多 $\dim H$。由同一外积论证，每个 $R_{H,j}\star Z_{H,j}$ 都可加到 (1) 的相应层的和中。只取 $j\le l$，其中 $l$ 是 $L$ 的最大 Smith 指数。记扩大后的维数为 $m_j$，并取
\[
 s=-\min_i v((L^{-1}b)_i),\qquad
 s'=-\min_i v((L^{-1}c)_i),\qquad
 \gamma=t^{s+s'} (B^tL^{-1}b)\star (B^tL^{-1}c).
\]
最后的 $\star$ 对两个向量仅表示坐标乘积。$0\le s,s'\le l$。令 $j_0$ 为 $\gamma$ 分量的最小阶，全零时为 $+\infty$。则
\[
 A(v)\ \ge\ \sum_{j=1}^l m_j
       +\max(0,s+s'+v(P)-j_0-l).
 \tag{2}
\]
事实上 $\sum_e\gamma_e dy_e=-t^{s+s'}dP$。除掉 $t^{j_0}$ 后，其系数非零模 $t$，在对数格中的阶至少 $s+s'+v(P)-j_0$。若超过 $l$，先增加这一条最高层向量，再向下逐层取基。原来每层的维数不减少。这种补偿允许 $b^tL^{-1}c$ 的首项相消。

对于 $H=\langle b\rangle$，$e_b(j)=r_j-\dim R_{H,j}\in\{0,1\}$，且 $\sum_j e_b(j)=s$。确实，限制到超平面的矩阵的非零 Smith 指数和由其最大阶子式的最小赋值给出，按伴随矩阵等于 $v(\det L)-s$。维数差至多一还可由模 $t^j$ 的核对超平面方程取核证明，其商为一个循环模。对 $c$ 同样成立。因此若 $j_0=0$ 且
\[
 m_j\ge 2r_j-1+(1-e_b(j))+(1-e_c(j))\quad(1\le j\le l),
\]
式 (2) 保证 $A(v)\ge2v(\det L)+v(P)=v(f)$。这是逐层的充分检验，维数有富余时可以只用总和。

## 环面内的限制

当所有 $y_e$ 都是单位时，$\bar B^t K_1(L)$ 是边空间中割空间 $C=\operatorname{im}B^t$ 与 $\operatorname{diag}(\bar y)^{-1}C^\perp$ 的交。因而任意支撑在 $S$ 的子空间 $U\subseteq U_1$ 都满足
\[
 2\dim U\le\dim(C\cap\kappa^S)+\dim(C^\perp\cap\kappa^S)
  =|S|-\big(\operatorname{rk}B_S+\operatorname{rk}B_{S^c}-m\big).
\]
若图拟阵连通且 $S$ 非空真，括号至少一。这个支撑界不用于有零坐标的中心。

这里没有证明 (1) 或 (2) 的充分条件对所有赋值成立。事实上[乘积图](triangle.md)必有非对数赋值，故这样的全称断言不可能成立。精确缺口是对存在这种赋值的图仍约束其相对标架在低 Hodge 次数中的像。

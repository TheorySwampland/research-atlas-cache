# 单点磁荷导数的对数首项

ising-05 · Lacia。条件证明。用[单站叶 (1)–(3)](site.md)、[平均势 (1)–(2)](mean.md)、[双标记递推 (2)–(3)](two.md)和上游原格输入。相关的正比上盖见 09 [虚场二点增强 (1)][growth]。这里给一枚远腿时对数的二次首项，系数为一。标记处的平方势无须有界。

## 结论

仍用[单站稿](site.md)的原格记号。$v$ 非负有限支撑，$i$ 任意站，$F(v)$ 是首枚正根的倒数。对形式角表 $a$ 令 $s_i(a)=\partial_i J(a)$，其中 $s_i(0)=1$。若 $F(v)\le c_0$，则
$$
 \boxed{\quad
     \|\log s_i-\partial_i J_3\|_v
         \le C F(v)^2\,\partial_i J_3(v).
 \quad}                                                            \tag{1}
$$
$\|\cdot\|_v$ 在每个多重系数上取模后按 $v$ 求和。尤其
$$
          \log\partial_i J(v)=(1+O(F(v)^2))\partial_i J_3(v),
       \qquad \partial_i J_3(v)\asymp\Pi_i(v).                       \tag{2}
$$
相对精度用于对数。未要求 $i$ 位于源内。所有常数均为模型常数。

## 按本层导数归一

如[格点作叶](site.md#格点作叶)，补齐邻站，取含锚点 $i$ 的确定切分。以下允许再标一站 $j$。$A_D=1+E_D+\mathrm iO_D$ 是只保留 $D$ 中剂量、给 $S_D$ 的归一消息，$a_D$ 为对应角表。写 $\mathcal P_D$ 为给壁投影。非叶两个儿子 $B,C$ 的递推写成
$$
      A_D=\mathcal P_D(A_B+A_C-1)+I_D(A_B,A_C),                     \tag{3}
$$
其中 $I_D$ 为[增量 (2)](two.md#归一消息与无标记上盖)。只读 $a$ 的多重系数时取
$$
       \|V\|_T=\sum_\nu T^{|\nu|}v^\nu\|[a^\nu]V\|_\infty,
       \qquad T\ge1,\quad T F(v)\le c_* .
$$
$c_*$ 取得足够小。记 $X_D=T H_D$，$\eta=\sup_D X_D\lesssim T F(v)$。无标记递推按[平均势 (2)](mean.md)和[单站稿](site.md)有
$$
                    \|O_D\|_T\lesssim X_D,\qquad
                    \|E_D\|_T\lesssim X_D^2 .                       \tag{4}
$$
该步只需平均三点势小。以下省略范数下标 $T$。对消息函数的微分一律先在形式角 $a$ 求出，再取范数。

对含 $i$ 的每个 $D$，记
$$
       s_i(D)=\partial_i J(a_D),\qquad
       B_D^i=\frac{\partial_i A_D}{s_i(D)} .
$$
用上标 $o,e$ 表消息的奇、偶分量，$\mathrm i$ 因子已提出。则 $\ell((B_D^i)^o)=1$。当 $D$ 为非叶，记 $D_i$ 为含 $i$ 的儿子。$I_D'$ 表对输入消息的微分，$B_{D_i}^i$ 填入相应儿子槽，另一槽用零。置
$$
       U_D^i=I_D'[B_{D_i}^i],\qquad
       e_D^i=\ell((U_D^i)^o).
$$
有精确恒等式
$$
 \begin{aligned}
   s_i(D)&=s_i(D_i)(1+e_D^i),\\
   B_D^i&=\mathcal P_D B_{D_i}^i+V_D^i,\qquad
   V_D^i=\frac{U_D^i-e_D^i\mathcal P_D B_{D_i}^i}{1+e_D^i},
              \qquad \ell((V_D^i)^o)=0 .
 \end{aligned}                                                       \tag{5}
$$
由 (3) 对角求导并取远端泛函即可。叶处 $s_i(D)=\sec^2 a_i$，$B_D^i$ 是 $\mathrm i$ 乘中心站给叶壁的预测。

## 零磁增量沿链求和

有
$$
  \|(B_D^i)^o\|\le A g_D,\qquad
  \|(B_D^i)^e\|\le B g_D X_D,\qquad
  \|e_D^i\|\le C X_D^2 .                                           \tag{6}
$$
先假定低层两项成立。由 (3) 的有理积式和 (4)，$U_D^i$ 的奇、偶部及 $e_D^i$ 分别至多
$$
       C(A+B)g_D X_D^2,\qquad
       C(A+B X_D^2)g_D X_D,\qquad C(A+B) X_D^2 .
$$
奇导数在奇增量还乘两次 $X_D$，偶导数在偶增量同样多两次。儿子 $g_{D_i}\asymp g_D$、$X_{D_i}\lesssim X_D$。取 $\eta$ 足够小使 $\|e_D^i\|<1/2$。由 (5)，$V_D^i$ 的奇、偶部至多
$$
            C(A,B)g_D X_D^2,\qquad
             [C A+C(A,B) X_D^2]g_D X_D .
$$
现在把 (5) 从叶展开到任一祖先 $P$。叶奇部投影恰为 $\mathrm i$ 乘 $i$ 站给 $S_P$ 后的预测，范数至多 $C g_P$，近叶由 $r_P$ 有界处理。每个增量的奇部具有零磁系数，故[标记切分 (4)](anchor.md)可只用 $K_1$，其代价总计至多
$$
          C(A,B)g_P\eta^2
              \sum_{D\preceq P,\ i\in D}(r_D/r_P)^\gamma
                            \lesssim C(A,B)g_P\eta^2 .
$$
偶部用 $\sum K_2(P,D)g_D X_D\lesssim g_P X_P$，见[双标记递推 (4)](two.md#单标记)。依次取 $A$ 支付叶项，$B$ 支付偶部主上盖，最后取 $c_*$ 使 $\eta$ 充分小，归纳即得 (6)。没有对整条链的 $\sum X_D^2$ 作小量假设。

## 取对数

叶的 $\log\sec^2 a_i$ 范数至多 $C T^2 v_i^2$。由 (5)–(6) 及[标记链 (6)](anchor.md)，
$$
         \|\log s_i\|_T
              \le C T^2\left(v_i^2+\sum_{D\ni i} H_D^2\right)
              \lesssim T^2\Pi_i(v) .                               \tag{7}
$$
原点展开的对数由各层小对数之和给出。$\log s_i$ 为偶级数，二次项是 $\partial_iJ_3$。取 $T=c_*/F(v)$，四次及以上的余项按 $T^{-4}$ 回到终点，即为 (1)。$F(v)=0$ 时可直接令 $T$ 趋于无穷。最后由[单站三次式 (2)](site.md)和二幂球求和得到 (2)。

另记实包络处的一个后果。按角表正系数，$s_i(D)$ 随节点向上非减。由 (6) 在 $T=1$ 使用，
$$
    1\le\frac{s_i(D)(v)}{s_i(D_i)(v)}\le1+C F(v)^2 .                 \tag{8}
$$
单叶的 $s_i=\sec^2 v_i$ 也在 $[1,1+C F(v)^2]$ 内。以下[二阶响应](hessian.md)只需逐步增长率 (8)。

[growth]: ../../20261211-ising-c4-09/growth.md

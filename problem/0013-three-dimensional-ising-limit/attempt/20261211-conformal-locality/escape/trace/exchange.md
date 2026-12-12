# 将第二份推进轨道放入第一份真空

沿用[分层算符 (1)](annulus.md)和[局部推进 (1)–(4)](boost.md)的候选前提。这里 $w(b)=O(b^a)$，$a>1$。取 $B_d$ 为该页实真面磁窗，支在右半面且与楔顶距离同为 $d$ 量级，式中 $\Delta$ 为短距固定点 $Q$ 的磁维数。令 $K_X,K_Q$ 为两侧真实楔的推进生成元。$X$ 在物理坐标用 $X/A$ 的单位。写
$$
              C_d=[B_d]_{[-H,H]},\qquad
             C_d(t)=e^{it K_Q} C_d e^{-it K_Q}.
$$
括号表示实谱裁切。$C_d(t)$ 先在 $Q$ 中定义，按[共同零面代数](screen.md#同一张零时面的代数识别)逐个有界片搬到 $X$。它属于半径 $C_f d e^{|t|}$ 内的零时面代数，并在两个表示中都属于右楔。$H$ 将按下式选取。

## 结论

取 $1<\rho<\min(a,p_*,2\alpha)$。设 $g$ 在 $|\Im k|<2$ 全纯，在各闭内带连同各阶导数均有 Gaussian 衰减，
$g(k)=\int \varphi(t)e^{itk}dt$。设 $s$ 为实数，$l=d e^{|s|}<1/2$。取 $H=C\sqrt{\log(2/l)}$，$C$ 充分大。则有
$$
 \boxed{\quad
     \left\| g(K_X)e^{isK_X} B_d\Omega_X
              - \int_\mathbb R\varphi(t-s) C_d(t)\Omega_X\,dt\right\|
                 \le C_{f,g,\rho} (1+|s|)^4 l^\rho .
      \quad}                                                        \tag{1}
$$
若只使用 $Q$ 的真空，同一估计可按需取得 $l$ 的任意预定正次幂，增大 $H$ 的固定系数即可。与[局部推进稿](boost.md)的差别是 (1) 全部在 $X$ 的空间内，右边比较波由 $Q$ 的局部算符先经共同的真面识别，再作用在 $X$ 的真空上。对固定 $s$，这里可保留严格高于一次的速率。未取两种真空的全局酉辨认。

## 两个楔的局部实波

由[局部图](boost.md#共同反射和局部图)在每个有限时间段的菱形包含，$C_d(t)$ 属于共同的有界片代数，且可在两份右楔使用。记 $C_d'(t)$ 为其几何楔反射。该反射的空间变换和复共轭与局部同构相容，故无论先反射再搬运还是先搬运再反射，结果相同。两个表示各有
$$
      \tau(K_i) C_d(t)\Omega_i=C_d'(t)\Omega_i,
       \qquad \tau(k)=e^{-\pi k},\qquad i=X,Q .                      \tag{2}
$$
确实谱裁切实，故这就是 Tomita 等式。仅在 $Q$ 中还使用 $C_d'(t)\Omega_Q=e^{itK_Q} C_d'(0)\Omega_Q$。轨道算符积分在紧时间段作弱积分，局部正规同构保持这些积分。任意一点作用在真空上的向量在紧段可作二次空间积分，由原来的强连续性及正规性得到。无穷尾按算子范数积分上盖处理。

## 一族有界算符

写 $h(k)=e^{isk}g(k)$。用[局部推进稿 (3)](boost.md#分差的-fourier-核)的 $b(u,v),c(u,v), b_1(u,t),c_1(u,t)$。为控制随 $u$ 的变化，取任意
$$
             \rho<\rho'<\min(a,p_*,2\alpha),\qquad
                  \rho'<\sigma<\lambda<2 .
$$
存在 $c_0>0$，使 $j=0,1$ 时
$$
 \begin{aligned}
   |\partial_u^j b_1(u,t)|+|\partial_u^j c_1(u,t)|
          &\le C e^{-j c_0|u|}(1+|s|)^3 e^{-\lambda(|t|-|s|)_+},\\
   |\partial_u^j b(u,0)|+|\partial_u^j c(u,0)|
          &\le C e^{-j c_0|u|}(1+|s|)^3 .
 \end{aligned}                                                       \tag{3}
$$
补充 $j=1$ 时的核验。$|\Im v|\le\lambda$ 且 $|\Re v-u|\le1$ 时差商用至多三阶导数，Gaussian 上盖吸收 $e^{\pi|u|}$。在另两段改写
$$
    c(u,v)=(h(u)-h(v))\,D(v-u),\quad
      b(u,v)=(a(u)-e^{\pi u}h(v))\,D(v-u),
      \quad D(z)=(1-e^{-\pi z})^{-1},\quad a(u)=e^{\pi u}h(u).
$$
对 $\Re v\ge u+1$，$D-1$ 及其两次内导数为 $O(e^{-\pi(\Re v-u)})$。取 $\partial_v\partial_u$ 后，含 $h(u)$ 或其导数的项仍由指数和 Gaussian 处理；含 $h(v)$ 或导数的项在 $u>0$ 时用 $v$ 端的 Gaussian，在 $u\le0$ 时用 $D-1$ 的指数或显式 $e^{\pi u}$。对 $\Re v\le u-1$，用 $D=O(e^{\pi(\Re v-u)})$，且 $e^{\pi u}D(v-u)=-e^{\pi v}/(1-e^{\pi(v-u)})$，后者取 $u$ 导数还多一份 $O(e^{\pi(\Re v-u)})$。故积分于 $\Re v$ 后都有 $e^{-c_0|u|}$ 上盖，$v=0$ 的原分差亦同。移动 Fourier 积分即得 (3)。

置 $\delta=l^M$，$M$ 充分大且固定。对每个实 $u$ 定义
$$
 \begin{aligned}
       E_u={}& h(u) C_d-\int \varphi(t-s)C_d(t)dt
                          -c(u,0) C_d+b(u,0)C_d'(0)\\
       &-\int_{|t|>\delta}
          \left[c_1(u,t)(C_d(t)-C_d)
                  -b_1(u,t)(C_d'(t)-C_d'(0))\right]\frac{dt}{2\pi i t}.
 \end{aligned}                                                       \tag{4}
$$
本式是共同零面代数的算符范数极限。$E_u$ 和 $\partial_u E_u$ 在从半宽 $C_f l$ 开始的二幂片分层中，其第 $k\ge0$ 层的范数分别至多
$$
       C e^{-j c_0|u|}(1+|s|)^4 H\log(2/l)\,2^{-\sigma k}
                               \qquad(j=0,1).                      \tag{5}
$$
确实先取 $|t|\le|s|$，再取其余按 $|t|-|s|$ 每 $\log 2$ 长一段。在零处 $|t|>\delta$ 至多花固定倍对数，$|t|>1$ 至多再付 $C(1+|s|)$。$\varphi$ 的指数尾来自 $g$ 的闭内带估计；(3) 给其余尾。紧段内求 $u$ 导数可直接对标量系数微分，局部同构对算子范数连续。

## 在参考真空上消去

在 $Q$ 中，如果磁窗不裁切、第二份积分不删零段，(4) 作用于真空精确为零。这里仅用向量积分，未将无界场的积分指定为有界算子。事实上按 $K_Q$ 作谱分解时，实窗真空波 $z=B_d\Omega_Q$ 和反射波分别是 $z,\tau(K_Q)z$。因此逐频率 $v$ 的乘数为
$$
               h(u)-h(v)-c(u,v)+b(u,v)\tau(v)=0.
$$
$v$ 穷尽用[推进连续模](boost.md#零端和截断)及 (3)。同一步骤可求一次 $u$ 导数。去掉 $|t|\le\delta$ 的误差至多 $C(1+|s|)^3 e^{-j c_0|u|}\delta^{1-\Delta}$。其余各项再作谱裁切，因 Wick 上盖，实窗和反射窗的真空波误差均为 $O(l^N)$，其中 $N$ 任意预定，$H$ 中的常数按需增大。故可使
$$
       \|(\partial_u^j E_u)\Omega_Q\|
                        \le C e^{-j c_0|u|}(1+|s|)^4 l^{3},
                                    \qquad j=0,1 .
$$
对 (5) 以 $C_f l$ 为实际长度单位应用[分层比较 (1)](annulus.md#支撑半径可增长的算符在真空上的比较)，用 $\rho'$ 取代该稿的 $\rho$。等价地先把各片按 $C_f l$ 换至 $Z_{\log(C_f l)}$ 的坐标，$Q$ 的幂归一使这一换元在参考端仍用同一真空。由 $\rho'>\rho$ 吸收对数，得
$$
   \boxed{\quad
       \|(\partial_u^j E_u)\Omega_X\|
                       \le C e^{-j c_0|u|}(1+|s|)^4 l^\rho,
                               \qquad j=0,1 .
      \quad}                                                        \tag{6}
$$
$l$ 未小到 $C_f l<1$ 时可直接用普通范数。所取 $C_f$ 在两个表示中相同。

## 恢复第一份谱

记 $P(du)$ 是 $K_X$ 的谱测度。由 (6)
$$
        \left\|\int P(du)E_u\Omega_X\right\|
                \le \|E_0\Omega_X\|
                    +\int_{\mathbb R}\|(\partial_u E_u)\Omega_X\|\,du .
$$
具体先取有限区间及阶梯求和，沿 $u$ 积分导数，导数前面的各谱投影和是压缩，故有此界。两端取极限用导数的绝对可积性和谱投影强收敛。对于 (4)，因 $\delta>0$ 固定，可逐项以谱演算和 $t$ 积分求值。$c=\tau(u)b$，$c_1=\tau(u)b_1$，由 (2) 后两对项完全消失。因此上述积分恰为
$$
               h(K_X) C_d\Omega_X
                         -\int\varphi(t-s)C_d(t)\Omega_X\,dt .
$$
第一项由 $X$ 的短距磁二点上盖和 Wick 去掉实谱截断，误差可预定为 $O(l^3)$。这证明 (1)。

本比较无需真实推进与局部零面同构对易。未将 $C_d(t)\Omega_X$ 逐点认作 $e^{it K_X} C_d\Omega_X$，也未在升高的推进频率上给出相同上盖。

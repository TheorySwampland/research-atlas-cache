# 位置变速后的算子域估计

采用[跳项上盖 (1)–(2)](majorant.md)、[联合闭型 (1)–(2)](../shell/form.md)和[梯度传递 (1)](../shell/transfer.md)。传递所需的入域输入取 t16x [联合入域 (1)](../../20261211-ising-kac-fold/mirror/domain.md)或 t15j [联合入域](../../20261211-ising-c4-05/evolution/domain.md)。各自仍依赖同题普通热浴等候选结果。令 $A=D^*D$，$B_c=D^* cD$ 取[最大型域](clock.md)，写 $B=B_{1+|y|^2}$。以下在任一条实际切线上成立。

给定 $q>2$，令 $c_N=1+(|y|\wedge N)^2$，$1\le N\le\infty$。若 $v\in\operatorname{Dom}B_{c_N}\cap L^q$，则

$$
 \boxed{\quad v\in\operatorname{Dom}A,\qquad
       \|Av\|_2\le C_q(\|B_{c_N}v\|_2+\|v\|_q) .\quad}             \tag{1}
$$

常数在 $N$ 与切线中统一。若 $c$ 为有正下盖的有界 Lipschitz 函数，在固定紧集外为常数，则

$$
 \boxed{\quad\operatorname{Dom}B_c\cap L^q
                   =\operatorname{Dom} A\cap L^q,\qquad
           \|B_c v\|_2+\|v\|_q\asymp_{c,q}\|Av\|_2+\|v\|_q .\quad} \tag{2}
$$

这约束**记录函数**的大小，未假定标记梯度满足额外的高矩界。

## 联合边型

用 $\mathscr V,\mathfrak h,K$ 表未加权的联合边型域、型和生成元，$V=b_{AH}$ 是有界势。由梯度传递及谱函数演算，

$$
  v\in\operatorname{Dom}A\ \Longrightarrow\
   W=Dv\in\mathscr V,\qquad \mathfrak h(W,W)=\|Av\|_2^2 .
$$

若 $v\in\operatorname{Dom} A^{3/2}$，还有 $KW=D Av$。对有界 Lipschitz 位置乘子 $b$，紧集外为常数，设

$$
               J_b(y)=\int k(y,z)|b(y)-b(z)|^2M(dz).
$$

给定 $W\in\mathscr V$ 满足 $\int J_b |W|^2d\mu<\infty$，则 $b W\in\mathscr V$ 且

$$
  \mathfrak h(b^2 W,W)
          =\mathfrak h(bW,bW)
              -E\iint k(y,z)(b(y)-b(z))^2
                               W(y)W(z)M(dy)M(dz).                \tag{3}
$$

这里写实变量，复数可取实部。式子在型核上由展开成立，$b$ 可先作保统一 Lipschitz 界的光滑逼近，按[全平面尾 (1)](../shell/tail.md)传递。对一般 $W$，先用有界光滑实截断，固定截断后用同界核逼近。具体在核逼近前后施加同一光滑截断，记录梯度按乘积法则与支配收敛，跳差按差商有界及原跳差的二次收敛，沿子列即可传递。核中位置与记录的光滑复合可在紧集上连同一阶导数用有限分离和逼近。乘上 $b$ 后的附加跳差只需 $J_b$ 可积。最后撤截断，附加项用 $J_b|W|^2$ 可积。$b^2$ 同理。特别

$$
       \mathfrak h(b^2 W,W)\ge-\int J_b|W|^2d\mu,\qquad
       \mathfrak h(bW,bW)
            \le C_b(\mathfrak h(W,W)+\|W\|^2)+2\int J_b|W|^2d\mu .
                                                                    \tag{4}
$$

上界直接用两份跳差及 $V$ 有界。由[联合闭型 (2)](../shell/form.md)，$\|D^*bW\|^2\le\mathfrak h(bW,bW)$。

## 标量上盖的使用

设 $Y\ge0$ 的所有有限矩和 $\Gamma_c(Y)$ 的所有有限矩有界，$Y$ 属于 $B_c$ 型域。则对 $v\in\operatorname{Dom}B_c\cap L^q$ 有

$$
 \begin{aligned}
     \int c Y |Dv|^2d\mu
       &\le \|Yv\|_2\|B_c v\|_2+
                     \|v\Gamma_c(Y)^{1/2}\|_2\|B_c^{1/2}v\|_2\\
       &\le C_{Y,q}\|v\|_q(\|B_c v\|_2+\|B_c^{1/2}v\|_2).
 \end{aligned}                                                       \tag{5}
$$

先用 $(Y\wedge L)$ 乘以 $v$ 的双边实截断对 $B_cv$ 作型测试。对截断取乘积法则，用 Cauchy 后送两阈到无穷即可。最后一行只需两个上盖的 $2q/(q-2)$ 次矩。若将 $c$ 换成小于它的权，仍可使用同一批上盖。

## 有界位置速率

先设 $0<d\le c$，$c$ 有界 Lipschitz 且在紧集外恒定。给定 $v\in\operatorname{Dom}A\cap L^q$，在 (5) 中取速度一、$Y=Y_c$ 为[上盖 (2)](majorant.md)的记录量，故 $\int J_c|Dv|^2d\mu$ 有二次齐次上盖。由 (4)，$c Dv$ 在联合域，$D^* c Dv\in L^2$，且有 (2) 所需上界。于是 $v\in\operatorname{Dom}B_c$。

反向令 $v\in\operatorname{Dom}B_c\cap L^q$，$v_t=(1+tA)^{-1}v$。$v$ 在 $A$ 型域，故 $v_t\in\operatorname{Dom} A^{3/2}$，并有 $\|v_t\|_q\le\|v\|_q$。置 $W_t=Dv_t$。用 $A v_t$ 测试，精确得到

$$
 \begin{aligned}
        \langle B_c v,A v_t\rangle
            &= \mathfrak h(c W_t,W_t)+t\int c |D A v_t|^2d\mu\\
            &\ge \tfrac d2\|A v_t\|_2^2-\int J_b|W_t|^2d\mu ,
                   \qquad b=(c-d/2)^{1/2} .
 \end{aligned}                                                       \tag{6}
$$

$J_b$ 项由 (5) 取速度一、$Y=Y_b$ 控制，特别 (3) 用到的乘子都合法。用 $\|A^{1/2}v_t\|_2^2\le\|v_t\|_2\|A v_t\|_2$ 吸收，得 $\|A v_t\|_2\le C_{c,q}(\|B_c v\|_2+\|v\|_q)$。按谱函数令 $t\downarrow0$ 即证 (2)。同样令 $t\downarrow0$ 并保留 (6) 右侧的跳项上盖，可用任意分解 $c=d_0+b^2$，$d_0>0$，得到

$$
      d_0\|Av\|_2^2\le\langle B_c v,Av\rangle+
                                  \int J_b |Dv|^2d\mu .            \tag{7}
$$

的确此时 $v_t\to v$ 在 $A$ 图及 $L^q$，故 (5) 对差保证 $J_b$ 加权梯度的强收敛。

## 二次速率

固定有限 $N$，在 (7) 取 $c=c_N$、$d_0=1$、$b=|y|\wedge N$。用[上盖 (1)](majorant.md)得到 $J_b\le c_N Y$，$Y$ 的各项控制统一于 $N$。因此 (5) 现在可用**加权** $B_{c_N}$，直接得 (1)，常数不随封顶增大。

最后对 $v\in\operatorname{Dom}B\cap L^q$ 令 $f=(I+B)v$。此时只有 $f\in L^2$。为传递 (1)，先在 $f\in L^q$ 时取 $v_N=(I+B_{c_N})^{-1}f$。单调型极限给二次收敛，$L^q$ 收敛可先取 $f$ 的有界截断，用二次收敛及共同上确界插值，再用预解式在 $L^q$ 的压缩性。于是 $B_{c_N}v_N=f-v_N\to Bv$ 二次强收敛，(1) 及 $A$ 的弱闭性证明此情形。一般情形先用 $v^\epsilon=(I+\epsilon B)^{-1}v$，则 $(I+B)v^\epsilon=v^\epsilon+(v-v^\epsilon)/\epsilon$ 在 $L^q$，且 $v^\epsilon$ 在 $B$ 图及 $L^q$ 中趋于 $v$。再用一次弱闭性即证。所需预解式的 $L^q$ 强连续性由有界截断和二次收敛同样可得。

合并[第一谱点高矩 (1)](moment.md)，每枚单位递增第一特征向量 $g$ 都有统一的 $\|A g\|_2$ 上盖，且 $Dg\in\mathscr V$，包括联合记录导数和位置跳差两种能量。

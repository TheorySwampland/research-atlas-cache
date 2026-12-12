# 随机切分的壁距与三次求和

本端 `ising-c4-01`。几何引理，供[条件消息](message.md)及[弥散窗](diffuse.md)使用。只需一个正函数 $g(r)$ 满足
$$
         c(r/R)^\beta\le g(R)/g(r)\le C(r/R)^\alpha
                          \qquad(0<r\le R,\quad 0<\alpha\le\beta<3/4).
$$
常数可在每行改变。取有界非负紧支密度 $h$，也以 $h$ 表其测度。距离用最大范数，记
$$
     b_*=\sup_{x,r}g(r)h(B_r(x)),\qquad
     S=\iiint g(\operatorname{diam}\{x,y,z\})^2\,dh(x)\,dh(y)\,dh(z).
$$
固定三个指数
$$
     \beta/3<\eta<1-\beta,\qquad 0<a<\eta-\beta/3,\qquad
                          0<\gamma<1-\beta .
$$
后文可把 $\gamma$ 取为小于[有号投影误差][odd]指数的任一这样的数。$\beta<3/4$ 恰使前两步选择可行。

## 树和估计

以一只含整个支撑于其中心半盒内的大立方为根。矩形盒 $C$ 的最长边记 $r_C$，$g_C=g(r_C)$，$b_C=g_C h(C)$。沿最长坐标在中间三分之一处作一张垂直切面 $F_C$，分为两个儿子。最长坐标有多个时按固定次序取。只取满足
$$
          \int_C g(d(x,F_C))
              \left(\frac{r_C}{d(x,F_C)}\right)^\eta dh(x)
                         \le C_0 b_C                                 \tag{1}
$$
的切面，在可用位置上按均匀分布取样。给定此前切分后逐盒独立取。因 $\beta+\eta<1$，按全段平均左边至多 $C b_C$，$C_0$ 取足够大使至少一半可用。因此给定以前所有切面，下一张面的坐标密度至多 $C/r_C$。最短边总不少于 $r_C/3$，每过三代最长边至多为原来的 $2/3$，每一代至少为原来的 $1/3$。一条链每个二幂尺度至多有固定多个盒。

令 $d_C(x)=d(x,\partial C)$。写 $D\preceq C$ 表示 $D$ 是 $C$ 或其后代。定义非负数组和矩阵
$$
   H_C=\int_C g(d_C(x))\left(\frac{r_C}{d_C(x)}\right)^a dh(x),
   \qquad
   K(C,D)=
    \frac{g(s)}{g_D}\left(\frac{r_D}{s}\right)^\gamma,\qquad
   s=r_D+d(D,\partial C)
                            \quad(D\preceq C).
$$
其余项为零。$K(C,C)=1$。对最近一代 $K(C,D)\asymp1$。若 $D\preceq B\preceq C$，则 $K(C,D)\le C' K(C,B)$。因为若 $B$ 到外壁距离不大于 $r_B$，右端的核已有固定正下盖，否则两距离可比。这里及下文常数用 $C'$ 或隐式上盖记，盒名 $C$ 不参与常数运算。

任意有限深度截断上，一致有
$$
 \boxed{\qquad
   b_C\lesssim H_C\lesssim b_*,\quad
   H_A+H_B\lesssim H_C\quad(A,B\text{ 为儿子}),\quad
   KH\lesssim H .
   \qquad}                                                         \tag{2}
$$
取任意固定非负整数 $q$，$K^q$ 指矩阵幂，$H^k$ 指逐项幂，则
$$
 \boxed{\quad
    \mathbb E\sum_C
       \frac{(K^q H^3)_C+ H_C(K^q H^2)_C}{g_C}
                                \lesssim_q S .
    \quad}                                                         \tag{3}
$$
对不截断的树有
$$
                   c S\le\mathbb E\sum_C b_C^3/g_C\le C' S .        \tag{4}
$$
上盖甚至逐树成立。任一固定 $h$，只取深度至少 $n$ 的层时，上式的上盖和趋零。最后一条也适用于 $\sum_C H_C^2/g_C$，此时常数可依赖 $h$，无需取期望。

## 继承壁

每个盒子的每一面来自根外壁或某个祖先的切面。统一用 $F_E$ 表在 $E$ 处产生的面，并将根外壁也按只多固定几项计入。令
$$
               m_{E,D}=\int_D g(d(x,F_E))
                        (r_E/d(x,F_E))^\eta\,dh(x).
$$
由 (1)，固定产生处 $E$，对不相交的 $D\preceq E$ 有 $\sum_D m_{E,D}\lesssim b_E$。若 $D$ 的某面继承自 $E$，到该面所在平面的距离至多 $r_D$，故在 $H_D$ 中这一面的贡献至多
$$
                          (r_D/r_E)^{\eta-a}m_{E,D}.                \tag{5}
$$
每个 $D$ 只有六面。于是 $H_D\lesssim b_*$。儿子新添的两张面用 (1)，继承面用父盒的同一积分，得 (2) 前两项。

固定 $C$，把 $KH$ 中所有后代盒的六面按产生处汇总。来自 $C$ 自身外壁的部分，固定 $x$ 和一张面，在包含 $x$ 的链上把 $(r_D/d(x,F))^a$ 求和，至多为 $C'(r_C/d(x,F))^a$。故代价至多 $C'H_C$。对在 $E\preceq C$ 中新添的面，由 (5) 按代求和并用 $K(C,D)\lesssim K(C,E)$，代价至多 $C' K(C,E)b_E$。再对 $E$ 求和时按 $x\in E$ 积分。沿含 $x$ 的盒链，
$$
             s_E=r_E+d(E,\partial C)\asymp r_E+d_C(x),
   \qquad
             \sum_E g(s_E)(r_E/s_E)^\gamma\lesssim g(d_C(x)).
$$
大于 $d_C(x)$ 的尺度用 $\alpha>0$，较小尺度用 $\gamma>0$。这给 (2) 末项。

## 随机壁的乘积估计

先证
$$
               \mathbb E\sum_C \frac{(K^q b^3)_C}{g_C}
                                                    \lesssim_q S .  \tag{6}
$$
展开为 $C_0\succeq C_1\succeq\cdots\succeq C_q=D$ 的链，最后的权写成
$$
       \frac{b_D^3}{g_D}\prod_{i<q}
                   \left[\frac{g_{C_{i+1}}}{g_{C_i}}K(C_i,C_{i+1})\right].
$$
在 $b_D^3/g_D=g_D^2 h(D)^3$ 中指定第一枚积分点 $x$。沿含 $x$ 的惟一链记 $s_i=r_{C_i}$。每个方括号至多
$$
          C'\left(\frac{s_{i+1}}{s_i}\right)^\gamma
             \left(\frac{s_i}{\max(s_{i+1},d_{C_i}(x))}\right)^{\beta+\gamma}.
                                                                    \tag{7}
$$
这是因为 $r_{C_{i+1}}+d(C_{i+1},\partial C_i)$ 与 $\max(s_{i+1},d_{C_i}(x))$ 可比。

固定这些 $s_i$ 的二幂尺度，写相应确定的上端为 $l_i$，$s_i\le l_i<2s_i$。减少或增加固定倍长只损失依赖 $q$ 的常数。我们证明 (7) 中第二因子的乘积在所有所选尺度的链上求和再取期望，有不依赖尺度的上盖。每个尺度最多固定个位置，可逐一指定到达该尺度的第几枚盒，未到达则贡献零。

给每个 $i<q$ 记一张实现 $d_{C_i}(x)$ 的面。将使用同一张原切面的指标分成一组。若某组的首末指标为 $a_0,b_0$，切面到 $x$ 的距离为 $d$，则该组各个未取幂的因子乘积至多
$$
             C_q\frac{l_{a_0}}{\max(l_{b_0+1},d)}
                                  \,\mathbf1_{\{d\le C' l_{b_0}\}} . \tag{8}
$$
这是因为比值对应从大至小的互不重叠尺度区间，截在同一个 $d$ 处后仍可望远镜。允许一组指标间有空档。末项指标的面是所在盒的面，给出距离限制。根的原外壁若被用到，对 $x$ 在原支撑的点有 $d\gtrsim r_{\rm root}$，其费用为常数。

对每组非根面，指定其产生盒的二幂尺度 $l\gtrsim l_{a_0}$ 及该尺度沿含 $x$ 的链上的次序。这个选择只规定编号，所用盒在切分前已由历史确定。由坐标条件密度上盖，(8) 的 $\beta+\gamma$ 次方在该步的条件期望至多
$$
       \frac{C_q}{l}\int_0^{C'l_{b_0}}
           \left(\frac{l_{a_0}}{\max(l_{b_0+1},t)}\right)^{\beta+\gamma}dt
                                              \le C_q l_{a_0}/l .
$$
由于 $\beta+\gamma<1$，对所有更大产生尺度求和有共同上盖。取多组的乘积时，先固定各个编号并放掉将来仍须继承该面的约束，只留 (8) 的距离限制。沿链按最后产生的指定切面向前逐次条件平均即可。识别相同编号的组已先合并，不会重复对同一随机数索取独立性。分组方式和每层编号数都只需固定有限个选择。于是所称的第二因子乘积估计成立。

现在按 $x,y,z$ 三个固定积分点，给最后尺度 $l_q$ 加上 $\operatorname{diam}\{x,y,z\}\le C'l_q$ 的必要条件，然后放掉 $y,z$ 对链的其余约束。由 (7) 第一因子，所有更大祖先尺度的求和至多为
$$
                     C_q\sum_{l_0\ge\cdots\ge l_q}
                                (l_q/l_0)^\gamma\le C'_q
$$
其中 $l_q$ 固定，求和只对其余二幂。对最后尺度的 $g(l_q)^2$ 求和则至多是直径处 $g^2$ 的常数倍，得 (6)。$q=0$ 给 (4) 的逐树上盖。下盖对给定直径 $d>0$ 的三点，从根开始沿含 $x$ 的链到首次进入边长至多 $M d$ 的盒。进入以前任一步切面分开三点的条件概率至多 $C'd/r_C$，所有这些步的费用至多 $C''/M$。取 $M$ 充分大，至少一半概率在进入时仍同盒，且该盒 $g_C^2\gtrsim_M g(d)^2$。若根已足够小，直接取根即可。积分得 (4)。

## 从盒质量换回壁积分

由 (5) 和每盒六面，只要把 $H_D^3$ 按各原切面 $F_E$ 的费用
$$
                        C' (r_D/r_E)^{3(\eta-a)}m_{E,D}^3
$$
分别估计即可。考虑 (6) 的链。若 $E$ 在 $C_0$ 及 $D$ 之间，将从 $E$ 往下的链收成单个末端 $E$。跨过 $E$ 的一步可用 $K(C_i,C_{i+1})\lesssim K(C_i,E)$，之后的各核有固定上盖。若 $E$ 在 $C_0$ 更上方，则直接用 $1/g_{C_0}\lesssim1/g_E$，所有核均有固定上盖。固定末端 $D$ 和产生处 $E$，被收掉的中间节点数的选法至多是 $C_q(1+\log(r_E/r_D))^{q+1}$。对固定深度的 $D$ 有 $\sum_D m_{E,D}^3\lesssim b_E^3$，因而上述多项式与 $(r_D/r_E)^{3(\eta-a)}$ 求和后只余 $C_q b_E^3$。在这个按原始 $K$ 收链的证明中甚至不需用 $3(\eta-a)>\beta$，取正数已够。由 (6) 对所有不超过 $q$ 的链长得 (3) 第一项。第二项由
$$
     H_C(K^q H^2)_C
             \le [H_C^2(K^q H)_C]^{1/2}
                              [(K^q H^3)_C]^{1/2}
$$
及 (2)、Cauchy 得到。

最后固定密度上界 $\Lambda$，有 $H_C\le C'\Lambda r_C^3 g_C$，由 $\beta+a<1$ 直接积分。每个小尺度 $r$ 上的盒数至多 $C'(r_{\rm root}/r)^3$，故该层的 $\sum H_C^2/g_C$ 至多 $C' \Lambda^2 r_{\rm root}^3 r^3 g(r)$。对高深度尾几何求和即得所称估计。实际使用 (3) 时将树截在任一有限深度，所有常数都与截断深度无关。

[odd]: ../../20261211-tangent-uniqueness/higher/signed.md

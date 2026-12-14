# 双标记 Ward 消去曲率项后的逐半径上盖

## 1　结果

沿用[曲背景任意壁 (1)–(5)](jrwall.md)、[真实半径的一阶系数 (1)–(7)](jrradius.md)、[共形变换和三球 Ward (5)–(6)](irfull.md)及各自候选前提，$X=X_v$ 有固定短端且 $h<2$。以下为纸面候选。对三球恒表给
$$
 \boxed{\quad
   B_v(s)=2\kappa_X s+O_X(1),\qquad
   b(\delta_s v)=\kappa_X s+O_X(1),\qquad
   H(\delta_s v)=\kappa_X s+O_X(\log(2+s)) .\quad}                   \tag{1}
$$
这里 $s\ge1$，第一式按每个半径成立。特别已有一份**有界**且能由固定物理比例的角区间一致逼近的曲率扣除量。未断言其符号。

记 $C_s$ 为物理球上的二阶 Weyl 连通测度，单位球坐标仍写 $x,y$，物理弦长为 $d_{xy}=s|x-y|$。$\chi\in C^\infty_c((1/2,2))$。对固定物理长度 $t$，定义
$$
 I_s(t)=\frac1{Vs^3}\int w_t(d_{xy})\,d C_s(x,y),\qquad
             w_t(d)=d^2\chi(d/t),\qquad
 I_\infty(t)=\int_{\mathbb R^3}w_t(|x|)C_X(|x|)\,dx .
$$
本稿 $C_X$ 为平直真实迹二点。更准确地，对 $0<t<c s$，可取小固定 $c$，
$$
   |D I_s(t)|+|I_s(t)-I_\infty(t)|
                        \le C_{\chi,X} t^{-1}(t/s)^e,\qquad e>1.   \tag{2}
$$
$D=s\partial_s$ 固定的是 $t$。因此扣除平直贡献以后，所有 $t\le\epsilon s$ 合计对 $B_v(s)-2\kappa_Xs$ 的影响至多 $C_X\epsilon^{e-1}$，不再有短端的不可见线性发散。

## 2　同时锁住两个标记的共形因子

在单位球坐标取 $f=\delta_s v$，$T_i=p_i f_i$，$U_i=p_i^2 f_i$。$C_s$ 正是 $\mathcal A''(f)[T,T]$ 的分离部分，测试和物理单位的换算已经包含在测度内，见[三球 Ward](irfull.md)。用 $C_s^{(3)}$ 记 $\mathcal A'''(f)[T,T,T]$，这里对三个耦合方向作线性微分。它在互离处就是[任意壁 (5)](jrwall.md)的三阶连通量。固定 $s$ 时该三次核在整球上一次可积，由[二次扣除核 (3)](uvspherepair.md)在任意固定次数保留三枚位置，$n$ 阶上盖只多固定次幂 $n^3$，对数的各项同理；显式二次有限部没有三阶。故可先作对称交换，再使用与 $s$ 无关的分离估计。

对光滑速度 $h_0(z)$，沿 $f_i\mapsto e^{\varepsilon p_i h_0} f_i$ 变形，标记也同时变化。分离 $C_s(x,y)$ 的微分为
$$
      h_0(x)\,C_s^{U,T}(x,y)+h_0(y)\,C_s^{T,U}(x,y)
                           +\int h_0(z)\,d C_s^{(3)}(x,y,z).        \tag{3}
$$
前两项按标记更换的分离测度或分布解释。$h_0=1$ 给 $D C_s$。对常向量 $a\in\mathbb R^4$，取球面共形场
$$
       V_a(z)=a-(a\cdot z)z,\qquad h_0(z)=-a\cdot z .
$$
此时 (3) 等于两点密度按 $V_a$ 的 Lie 导数。确实用[共形换元 (5)](irfull.md)对两枚中心的局部 Weyl 增量作混合导数，分离支撑消去局部异常，所得测度按共形流拉回。密度的 Lie 导数与标量测试的配对是该速度场负向微分测试。无需假设分离核可逐点微分。

对四枚坐标基 $a=e_j$ 先求导，然后在分布等式外逐项乘
$$
        a_j(x,y)=\frac{x_j+y_j}{1+x\cdot y}
$$
并求和，最后加上 $D C_s$。只在 $x,y$ 远离对跖且分离的区域操作。因为 $a(x,y)\cdot x=a(x,y)\cdot y=1$，两个 $U$ 项同时消去，得
$$
    D C_s+\sum_j a_j(x,y)\mathcal L_{V_j}^{x,y} C_s
          =\int\psi_{xy}(z)\,d C_s^{(3)}(x,y,z),\qquad
     \psi_{xy}(z)=1-\frac{(x+y)\cdot z}{1+x\cdot y}.                \tag{4}
$$
$V_j=V_{e_j}$。这里系数在 Lie 导数外，分部时仍要微分它。

## 3　固定物理弦长的微分

记 $c_{xy}=x\cdot y$，$V_j^{x,y}$ 在两点同时微分。直接算得
$$
  \sum_j a_j V_j^{x,y} d_{xy}=-d_{xy},\qquad
  \sum_j V_j^{x,y}a_j=\frac6{1+c_{xy}}-
                      \frac{2(1-c_{xy})}{1+c_{xy}}
                              =3+\frac{1-c_{xy}}{1+c_{xy}} .
$$
第一式也由弦长两端的倍率几何平均立即得到。将 (4) 与 $w_t$ 配对，微分测试的项和 $D w_t$ 抵消，系数中的三和体积的对数导数抵消。因此
$$
 \begin{split}
  D I_s(t)
   ={}&\frac1{Vs^3}\int w_t(d_{xy})
                  \frac{1-c_{xy}}{1+c_{xy}}\,d C_s(x,y)\\
      &+\frac1{Vs^3}\int w_t(d_{xy})\psi_{xy}(z)\,
                                              d C_s^{(3)}(x,y,z).
 \end{split}                                                       \tag{5}
$$
第一项由[任意壁 (5)](jrwall.md)至多 $C t^{-1}(t/s)^2$。

第二项分两种形状。先以 $d_{xz},d_{yz}\gtrsim t$，$r=\max(d_{xz},d_{yz})$ 按二幂档分。$\psi$ 模至多 $C(r/s)^2$，三阶密度模至多 $C t^{-6}r^{-3}(t/r)^e$。固定比例距离的壳在球上体积至多 $Cr^3$，故相加代价
$$
       C t^{-1}\sum_{t\lesssim r\lesssim s}(t/r)^e(r/s)^2
                         \le C' t^{-1}(t/s)^e ,
$$
其中 $1<e<2$。

余下以 $u=d_{xz}\ll t$ 为例，近区可取 $u<t/10$，对 $x,z$ 对称。因三阶核对称，在该区域内用
$$
       \tfrac12\big[w_t(d_{xy})\psi_{xy}(z)
                        +w_t(d_{zy})\psi_{zy}(x)\big]
$$
替代原权。任一项非零时 $d_{xy},d_{zy}\asymp t$。单独看 $\psi$ 只能给 $C tu/s^2$。交换后两个分子的和为 $2(1-x\cdot z)$，分母差为 $O(tu/s^2)$，且 $|w_t(d_{xy})-w_t(d_{zy})|\le Ctu$。所以组合模至多
$$
                               C t^2 u^2/s^2 .
$$
按最近距 $u$ 求和，代价至多
$$
    C\sum_{u\ll t} t^3 u^3 u^{-6}t^{-3}(u/t)^e\,t^2u^2/s^2
            \le C' t^{-1}(t/s)^2 .
$$
这里必须 $e>1$。另一端作相同交换。两个近区在 $w_t$ 支撑上互离，交换时可各自按 $d_{xz}<t/10$ 或 $d_{yz}<t/10$ 的整区计算。得 (2) 的微分界。

## 4　平直匹配和几何和

按[真实半径 (7)](jrradius.md)，固定 $t$ 时 $I_s(t)\to I_\infty(t)$。由 $s$ 至无穷按 $d\log s$ 积分 (5)，得 (2) 的差界。取非负 $\chi$ 给尺度 $t=2^j$ 的光滑单位分解。由球面恒等式与平直系数，
$$
             B_v(s)-2\kappa_Xs
                    =\frac{V s}{2}\sum_j \left[I_s(2^j)-I_\infty(2^j)\right].
$$
小于 $\epsilon s$ 的档由 (2) 得第 1 节所说的统一可删性。大于 $cs$ 的档按[任意壁 (5)](jrwall.md)及真实迹上盖各至多 $C t^{-1}$，合计乘 $s$ 仍有界。证 (1) 第一式。代入[全表体压 (2)](irbudget.md)的 $b$ 公式后再积分，得其余两式。

这一有界量仍含**两种**核。平直真实二点可以在磁弱极限中传递，曲背景分离二点是否由同一极限唯一决定、以及两者相减后是否有可用的符号，尚需另证。

# 空带变形的两侧熵消去

ising-04，Lacia。接[可变层距 (1)–(3)](../band/speed.md)。先给一般概率表上的结论，再用题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际切线。只允许改变无源空带的宽度，两侧读数各自刚性平移，不对胞内同时伸缩作估计。对实压强使用普通概率密度，不把压强的速度当作复零点的速度。

## 保持两个旧边际的试验

取两份概率 $\mu,\nu$。$p_0,p_1$ 是关于 $\mu\otimes\nu$ 的联合概率密度，两张表的边际都是 $\mu,\nu$。设
$$
     \max_j\|p_j-1\|_\infty\le\varepsilon,\qquad
     k=p_1-p_0,\qquad \varepsilon\le1/64.
$$
考虑实读数 $f(x,y)=f_-(x)+f_+(y)$，$g$ 也可分成两端相加。记
$$
   \Lambda_j(g)=\log\int e^g p_j\,d\mu\,d\nu,\qquad
   Q_0=e^{f-\Lambda_0(f)}p_0\,\mu\otimes\nu .
$$
取有限实读数，所用指数矩和混合一次矩有限。单端分别在本端的原边际下作归一化，
$$
      u=e^{f_-}/\mu(e^{f_-}),\quad v=e^{f_+}/\nu(e^{f_+}),\quad
      a=\mu(|u-1|),\quad b=\nu(|v-1|),\quad Z_0=\int u v p_0 .
$$
则有绝对常数 $C$ 使
$$
 \boxed{\quad
   \Lambda_1(g)\ge
      \Lambda_0(f)+E_{Q_0}(g-f)
       +\frac{\int(u-1)(v-1)k}{Z_0}
                 -C\|k\|_\infty^2(a+b)^2 .
   \quad}                                                          \tag{1}
$$
所以还可用较短的式子
$$
 \boxed{\quad
     \Lambda_1(g)\ge\Lambda_1(f)+E_{Q_0}(g-f)
                              -C\|k\|_\infty^2(a+b)^2 .
     \quad}                                                        \tag{2}
$$
同一侧的熵 $S_-=\mu(u\log u),S_+=\nu(v\log v)$ 只通过 $a^2\le2S_-, b^2\le2S_+$ 进入余项。若只需比较两份压强而 $g=f$，则精确地
$$
          \Lambda_1(f)-\Lambda_0(f)
               =\log\left(1+\frac{\int(u-1)(v-1)k}{Z_0}\right).
                                                                    \tag{3}
$$
这时单端为常数就完全没有费用。若另要求对任意 $g$ 保留旧的一阶响应，通常仍需 (2) 的平方费用。

### 证明

令 $\alpha,\beta$ 是 $Q_0$ 的两个边际，在 $\alpha\otimes\beta$ 下写 $q_0$ 为 $Q_0$ 的密度。以 $\overline k_\beta(x)=\int k(x,y)\,d\beta(y)$ 等记偏平均，令
$$
     q_1=q_0+k-\overline k_\beta-\overline k_\alpha+
                                        (\alpha\otimes\beta)(k).
$$
因为这份增量在两侧的行均值均为零，$q_1$ 给出一份保持两个边际的候选。具体有
$$
 \begin{aligned}
   d\alpha&=u\,\nu(p_0 v)\,d\mu/Z_0,\qquad
        d\beta=v\,\mu(p_0 u)\,d\nu/Z_0,\\
   \frac{q_0}{p_0}&=\frac{Z_0}{\nu(p_0 v)\,\mu(p_0 u)} .
 \end{aligned}
$$
三个式内的每个归一因子均在 $[1-\varepsilon,1+\varepsilon]$。$q_1\ge1/2$ 由 $|q_1-q_0|\le4\|k\|_\infty$ 即得。记 $Q_1=q_1\,\alpha\otimes\beta$。利用 $p_0-1$ 和 $k$ 在原边际的行均值均为零，有
$$
 \begin{aligned}
     \|q_0/p_0-1\|_\infty
       +\|\alpha-u\mu\|_{\rm TV,1}
       +\|\beta-v\nu\|_{\rm TV,1}
                    &\le C\varepsilon(a+b),\\
     \|q_1-q_0-k\|_\infty&\le C\|k\|_\infty(a+b).
 \end{aligned}
$$
这里 $\|\cdot\|_{\rm TV,1}$ 是总变差质量。第一行只用 $\|\nu((p_0-1)(v-1))\|_\infty\le\varepsilon b$ 及交换后的式子。第二行中 $\overline k_\beta$ 可减去 $\nu(k)=0$，其余两项同样处理。

计算相对于两张背景的相对熵之差。$\alpha,\beta$ 相对于原边际的两份熵严格抵消，剩下的是
$$
     \int[q_1\log(q_1/p_1)-q_0\log(q_0/p_0)]\,d\alpha\,d\beta .
$$
沿 $(q_0,p_0)$ 到 $(q_1,p_1)$ 的线段，记 $\dot q=q_1-q_0$。一阶项中 $\dot q\,(1+\log(q_0/p_0))$ 的积分等于零，因为括号分成两侧相加。余下的一阶项为 $-\int q_0 k/p_0\,d\alpha d\beta=-\int u v k/Z_0$。沿线段的二阶导数是
$$
          \frac1{q_\theta}\big(\dot q-(q_\theta/p_\theta)k\big)^2
                                 \le C\|k\|_\infty^2(a+b)^2 .
$$
确实分子中的差等于 $(p_0\dot q-q_0 k)/p_\theta$。由相对熵变分式，在新表试用 $Q_1$，旧表的 $Q_0$ 则取等。$E_{Q_1} g=E_{Q_0} g$，因此得到 (1)。分母的直接计算给 (3)，再用 $\log(1+x)\le x$ 得 (2)。

### 任意有号方差的单向估计

若 $p_s$ 在零点对实参数 $s$ 于 $L^\infty$ 可微，令 $Q_s$ 为 $p_s$ 按同一 $f$ 倾斜的真概率。由 (2) 取 $g=f+sF$，其中 $F$ 是两端相加的任意实读数，得到
$$
 \boxed{\qquad
    \left|\left.\partial_s\right|_0 E_{Q_s}F\right|^2
        \le C\,\|\dot p_0\|_\infty^2\,(a+b)^2
                                         \operatorname{Var}_{Q_0}F .
              \qquad}                                              \tag{4}
$$
在此式左侧，绝对值作用于零处的整个导数。确实先取 $F$ 有界，比较二次系数，对 $F$ 乘任意实数后优化，再按二次范数逼近。对原格或切线的实磁窗有直接指数矩上盖。与逐侧保留相对熵不同，(4) 在 $p_s$ 变化时不再支付单端的裸 Fisher 信息。

为了看出一侧为空仍需要平方项，可取两个独立公平符号 $x,y$ 的 $p_s=1+sxy$，$f_-=hx,f_+=0$。此时 $E_{Q_s}y=s\tanh h$，$\operatorname{Var}_{Q_0}y=1$。在 (4) 零点处 $b=0$ 仍有非零响应。把 $s$ 换成 $\lambda s$，若 (2) 仍要对全部 $g$ 成立，就不可能把平方费用统一改到 $o(\lambda^2)$。

## 对于变化的单一空带

固定两侧记录，不要求各自只读一个时刻。$p_r$ 只依赖中间空带总长度与原长的比值 $r$。假设
$$
          \sup_{r\ge1/2}
             \left(\|p_r-1\|_\infty+
             \|\partial_r p_r\|_\infty+\|\partial_r^2p_r\|_\infty\right)
                       \le\epsilon,\qquad \epsilon\ll1.
$$
以下以 $p_1$ 为原表，用 $\Lambda_r$ 表对应压强，$Q$ 是原表的真倾斜。存在 $A,B\ge0$ 使对所有 $r\ge1/2$ 及所有两侧相加的 $g$，
$$
 \boxed{\begin{aligned}
     \Lambda_r(g)&\ge\Lambda_1(f)+E_Q(g-f)
                           -(r-1)A-(r^{-1}-1)B,\\
             A-B&=-\partial_r|_1 \Lambda_r(f),\\
             A+B&\le C\big(\epsilon ab+\epsilon^2(a+b)^2\big).
 \end{aligned}}                                                     \tag{5}
$$
令 $H=-\partial_r|_1\Lambda_r(f)$，则 $|H|\le C\epsilon ab$。由 (1) 对 $1/2\le r\le2$ 作二阶 Taylor，$r>2$ 直接用密度上盖及一阶项，余项统一由
$$
         C\big(\epsilon ab+\epsilon^2(a+b)^2\big)
                                               (r-1)^2/r
$$
控制。取这一常数再加 $|H|$ 为 $B$，置 $A=B+H$，即可得 (5)。[可变层距稿 (1)](../band/speed.md)在这里的测度可以只放在空带上，取常密度，归一后总量各为 $A,B$。因为若空带内伸长率可变，总长度比仍是 $r$，逆伸长率的平均至少是 $1/r$。只需总长度至少为原来一半，未要求每点速度都有同一苛刻下限。一般不能在 $r\to0$ 时保留只用原分隔距离的同一小常数。

## 两个局部胞

取任意实际切线，以第三轴为时间，两个实读数的支撑各在半径 $r_-,r_+$ 的局部球中，两球之间可放一段长度 $D$ 的空时间带，$D$ 远大于两半径。准许的记录为各球内对自旋翻号合局部第一坐标镜像不变的资料。两枚镜面分别过相应的球心，平行于时间轴。例如源是对该镜像为奇的实磁窗，记录其任意可积函数。两端可各自取整份这样的局部信息。只改空带总长度，两边的相对位置保持。

采用[单面 Markov 转移及正半群](../../20261211-tangent-uniqueness/fk/single.md)、[站镜奇上盖](../../20261211-conformal-locality/fold/vector.md)、[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)及滑动幂。记 $K_X(R)$ 是体切线二点，$a_*>1/2,b_*<3/4$ 为下、上滑动幂。则 (5) 可用
$$
    \epsilon=C\,\frac{K_X(D)^2}{K_X(r_-)K_X(r_+)}
                                      (r_- r_+/D^2)^\eta,
                 \qquad \eta>0 .                                    \tag{6}
$$
特别在两半径同阶为 $l$ 时，$\epsilon\le C(l/D)^{4a_*+2\eta}$。在 (2) 中压强自身的两胞差已经原样保留，额外的一阶源校正费用只需 $(l/D)^{8a_*+4\eta}$ 量级乘 $(a+b)^2$。

证明时给两侧各取距离 $D/8$ 的切面。对一端的局部读数 $F$，其给定该面的条件均值，减去原均值后至多为
$$
           C\,\frac{K_X(D)}{K_X(r_\pm)}
                    (r_\pm/D)^\eta E|F|
$$
于上确界范数。翻号偶部用偶融合，翻号奇部同时为镜奇，用 $C(r_\pm/D)\sqrt{K_X(D)/K_X(r_\pm)}$，取 $\eta\le1-b_*$。先在原格站镜给有界连续局部柱函数作估计，区分两种奇偶。切线上用协变小窗和对称化，再用一次范数稠密逼近。格界对任意外记录一致，故也控制在相应面上对任意可积测试的配对。

两端的联合概率减独立乘积，等于上述两个中心化面代表之间用剩余时间半群配对。剩余时间即使是复数，只要实部非负，算子仍为压缩。因此对 $\Re r>1/4$，双线性配对以 (6) 乘两端一次范数为上盖。在有限记录的所有矩形指标上直接得到密度界，一阶二阶导数在 $r\ge1/2$ 用 Cauchy。一般记录可先用有限分割，分离变量的矩形分割给密度的同一上确界，导数的 Taylor 余项也一致，故假设成立。有关长串记录见[长空带稿](corridor.md)。

本页没有在所有任意 $g$ 上得到首项阶以下的总费用。若 $H$ 非零，任何具有 (5) 第一行的双侧比较都必须有 $A-B=H$，因此总费用至少 $|H|$。若要进一步消去，必须先保留 (3) 的精确两端相互作用，或从所比较的对象本身获得额外相消。

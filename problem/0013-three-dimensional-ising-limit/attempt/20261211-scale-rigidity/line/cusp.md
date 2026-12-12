# 点源能量态的高频谱与平移增量

固定一枚实际切线 $X$，采用[短时 (1)–(6)](short.md)、旋转不变性及[OS 正锥谱 (1)][cone]。记 $H$ 为无源生成元，$U_z$ 为面内平移，取其方向使 $U_z A_x(t)U_z^*=A_{x+z}(t)$。记 $(H,\mathbf P)$ 的联合谱为 $E(dp_0\,dp)$，$p_0\ge|p|$。以下允许 $v,w$ 复。

## 不要求切线有尺度律

给定 $v\in\mathcal E_{x,b}$、$w\in\mathcal E_{y,c}$，写 $m=bc\,{\bf1}_{x=y}\langle v,w\rangle$，$a(t)=t g_X(t)$。则 $t\downarrow0$ 时，
$$
 \begin{aligned}
  \langle v,(I-P_t)w\rangle
        &=m\int_0^\infty\min(t,r)K_X(r)\,dr+o(a(t)^2),             \tag{1}\\
  \langle (U_{tz}-I)v,(U_{tz}-I)w\rangle
        &=2m\int_0^{t|z|}r K_X(r)\,dr+o_z(a(t)^2).                 \tag{2}
 \end{aligned}
$$
特别是两边取同一非零有源向量，沿任一固定非零面方向，增量的二次范数与 $a(t)$ 可比，首项正比于 $b^2\|v\|^2$。沿各个趋零序列的核可以不同。

## 一次消去

对任意上述固定向量，[短时 (1)](short.md)和能量域条件给
$$
            (I-P_t)v=b A_x(t)v+O_v(\sqrt t+a(t)^2)
                                =b A_x(t)v+o_v(a(t)).
                                                                    \tag{3}
$$
令 $F(t)=\langle v,(I-P_t)w\rangle$，$D(t)=\int_0^\infty\min(t,r)K_X(r)\,dr$。由[短时 (3)](short.md)，
$$
      2F(t)-F(2t)=m q(t)+o(a(t)^2),\quad 2D(t)-D(2t)=q(t),
        \qquad q(t)=\int_0^t\int_0^t K_X(u+s)\,du\,ds .
$$
第二个等式直接分段积分。将 $F-mD$ 从 $t$ 开始向上二倍递推至固定小截断，尾部代价 $O(t)=o(a(t)^2)$，余项按
$$
             2^{-j} a(2^jt)^2/a(t)^2\lesssim 2^{-j(2\alpha-1)}
$$
一致可和。逐项取极限得 (1)。

## 联合谱的完整放大极限

沿任意 $t\downarrow0$ 的子列，使 $K_X(tu)/K_X(t)\to K_*(u)$ 在 $u>0$ 的紧集上一致。任意列都可再取这种子列，由实际切线空间的紧性，距一二点归一。在 $p_0\ge |p|$ 正锥上写 $\sigma_*$ 为该极限磁点的二点谱，
$$
      \int e^{-s p_0+ip\cdot z}\,d\sigma_*
                       =K_*(\sqrt{s^2+|z|^2}),\quad s>0 .
$$
可把点放在无源面两侧各 $\varepsilon$ 处定义磁点向量，以正距离处的二点收敛先求其二次极限。其联合谱测度再乘 $e^{2\varepsilon p_0}$ 不随 $\varepsilon$ 变化，因不同正距离由无源半群相联。由 $K_*(s)\to0$ 于无穷远，$\sigma_*$ 无原点质量。

对有限复测度 $\nu_{v,w}=\langle v,E(\cdot)w\rangle$，有有限测度的弱收敛
$$
 \boxed{\qquad
 \frac{1}{a(t)^2}\,(p\mapsto t p)_*
       \left[(1-e^{-t p_0})^2\,\nu_{v,w}\right]
          \ \Longrightarrow\
       m\,\frac{(1-e^{-p_0})^2}{p_0^2}\,\sigma_* .
 \qquad}                                                         \tag{4}
$$
推前作用在全部三个坐标。右侧密度在原点取一。其总质量有限，因为二重时间积分 $q_*(1)$ 有限。

证明时取 $s\ge0$、$z\in\mathbb R^2$，测试 $e^{-s p_0+ip\cdot z}$。由 (3) 与 $U_{tz}w\to w$，左侧积分等于
$$
       \frac{bc}{a(t)^2}\langle A_x(t)v,P_{st} A_{y+tz}(t)w\rangle+o(1).
$$
若 $v,w$ 是面磁多项式，按[短时 (3) 的切换计算](short.md)，括号内的内积为
$$
    \langle v,P_{(2+s)t}w\rangle
    \int_0^t\int_0^t
       K_X\!\left(\sqrt{(r+u+st)^2+|x-y-tz|^2}\right)\,dr\,du
         +O_{v,w}(t^2).
$$
该计算只对两枚 $A$ 的内积使用，测试多项式不必属于能量域。对任意 $v,w$ 用稠密性及 $\|A_x\|\lesssim a(t)$ 传递缩放极限。$x\ne y$ 时主项也为 $O(t^2)$，$x=y$ 时除以 $a(t)^2$ 并用可积的 $(r+u)^{-2\beta}$ 在单位方块上取极限，得到
$$
     m\int_0^1\int_0^1 K_*(\sqrt{(r+u+s)^2+|z|^2})\,dr\,du .
$$
这恰是右侧的变换。对 $v=w$，在 $z=0$ 的变换连续到 $s=0$ 控制高 $p_0$ 尾，联合紧性由正锥支撑。交叉测度由两个对角上盖的 Cauchy 不等式得紧性和总变差上盖，变换唯一性即给 (4)。

## 面内平移

在 (4) 上用函数 $2(1-\cos(p\cdot z))/(1-e^{-p_0})^2$。它在正锥有界，唯一可能的不连续点在原点。两份对角极限在原点均无质量，交叉项同样可以删去小邻域。于是 (2) 左边除以 $a(t)^2$ 的极限为
$$
 \begin{aligned}
      2m\int\frac{1-\cos(p\cdot z)}{p_0^2}\,d\sigma_*
       &=2m\int_0^\infty r\big[K_*(r)-K_*(\sqrt{r^2+|z|^2})\big]\,dr\\
       &=2m\int_0^{|z|} rK_*(r)\,dr .
 \end{aligned}
$$
第一步用正核的 Tonelli，第二步先积至 $R$，末端的差至多 $C|z|^2K_*(R)$。这也是 (2) 右侧主项除以 $a(t)^2$ 的极限。任意序列均能取得这样的再子列，故 (2) 沿全体 $t\downarrow0$ 成立。

(4) 识别的是单枚实际切线内所有点源能量态的高频谱。它尚未说明原格沿不同序列产生的 $K_*$ 必同一，也未从一个谱推出更高磁矩。

[cone]: ../../20261211-tangent-uniqueness/fk/single.md

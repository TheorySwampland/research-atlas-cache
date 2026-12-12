# 可积支上的时间零能量型

承接[交替公式 (1)](alternate.md)。本页假设连续去心热核 $K_X$ 局部可积，不假设任一条微观热方差收敛。$b$ 为有界紧支实空间剖面，$[b]^2$ 如交替稿。以下把生成元和它的闭半有界二次型用同一符号表示。则
$$
 \boxed{\quad
 \begin{aligned}
   \mathcal Q_b&=\mathcal Q_0=\operatorname{Dom}(1+H)^{1/2},\\
   H_b&=H-\mathfrak e(b)+\tfrac12[b]^2\,1,\\
   |\mathfrak e(b)[\psi]|&\le\delta H[\psi]+C_{\delta,b}\|\psi\|^2
                                    \qquad(\delta>0).
 \end{aligned}
       \quad}
 \tag{1}
$$
$\mathfrak e$ 对 $b$ 实线性，在严格正时间的磁多项式向量间，
$$
    \mathfrak e(b)([G],[F])
        =\int_{\mathbb R^2} b(x) J_X\big((0,x);\overline{\theta G}F\big)\,d^2x .
 \tag{2}
$$
这是时间零的能量密度在原磁 Hilbert 空间上的型。式 (1) 对每个有限剂量成立，不只是一阶微扰。在[不可积支](alternate.md)上，各非相同剖面的型域交为零，不能作这种共同型域的写法。

## 从交替读出完整型域

以下是对称乘积与型和关系的直接核对，亦可参照 [Kato 型乘积公式](https://arxiv.org/abs/math/0404409)。取 $c=(a+b)/2$，在[交替式 (1)](alternate.md)中将 $H_a,H_b$ 同时上移充分大的 $C$，置 $A=H_a+C,B=H_b+C$ 非负。此处大写 $A,B$ 表生成元。写
$$
        s=T/n,\quad
        S_s=e^{-s A/4}e^{-s B/2}e^{-s A/4},\qquad
        G=H_c+C+[a-b]^2/8 .
$$
$0\le S_s\le1$，$S_s^n\to e^{-TG}$ 强收敛，故 $G\ge0$。令 $L_s=(1-S_s)/s$。有 $(1+L_s)^{-1/2}\to(1+G)^{-1/2}$ 强收敛。事实上在 $[0,1]$ 上
$$
  f_n(x)=(1+n(1-x^{1/n})/T)^{-1/2}
       \longrightarrow f(x)=(1-\log x/T)^{-1/2},\qquad f(0)=0
$$
单调且一致，应用于 $S_s^n$ 即得。因而对 $\psi$ 属于 $G$ 的型域，可取
$\psi_s=(1+L_s)^{-1/2}(1+G)^{1/2}\psi$，使 $\psi_s\to\psi$ 且 $L_s[\psi_s]\to G[\psi]$。另一方面
$$
 L_s[\xi]=\langle\xi,(1-e^{-s A/2})\xi\rangle/s+
       \langle e^{-s A/4}\xi,(1-e^{-s B/2})e^{-s A/4}\xi\rangle/s .
 \tag{3}
$$
对 $\xi=\psi_s$ 先截到各生成元的有界谱带，后扩大谱带，得 $G[\psi]\ge(A[\psi]+B[\psi])/2$，含型域包含关系。

反之，$\psi$ 在共同型域时，$(e^{-s A/4}-1)\psi=o(\sqrt s)$，由谱定理和 $A[\psi]<\infty$。代入 (3)，因第二项可写成平方范数，得 $L_s[\psi]\to(A[\psi]+B[\psi])/2$。以 $(1+L_s)^{-1/2}$ 的强收敛作连续函数演算，先将能量截在任意常数再放开，得 $G[\psi]\le\liminf L_s[\psi]$。故
$$
      \mathcal Q_c=\mathcal Q_a\cap\mathcal Q_b,\qquad
      H_c+[a-b]^2/8=(H_a+H_b)/2
 \tag{4}
$$
作为完整闭型成立。给定任意 $c,a$ 可取 $b=2c-a$，故 $\mathcal Q_c\subset\mathcal Q_a$。互换即知全部型域相同。此处不能仅从一个稠密向量集上的矩阵元导数推出型域相同。

## 在磁核上认出导数

令 $F,G$ 如 (2)。由[时间扣除 (1)](duration.md)及可积性，$q_b(t)/t\to-[b]^2$。另有
$$
 \lim_{t\downarrow0}\frac{\mathcal D(b_t;\overline{\theta G}\,\tau_t F)
                -\mathcal D(0;\overline{\theta G}\,\tau_t F)}{t}
        =\int b(x) J_X\big((0,x);\overline{\theta G}F\big)\,d^2x .
 \tag{5}
$$
一次项为[分离插入](input.md)的连续性。说明高阶项可除以 $t$ 后同时送零，此步对不可积分支上的 $\mathcal D$ 本身同样成立。

所有热标签与磁读数相隔固定正距离。在原格对热标签用[热配对 (4)–(5)](pair.md)，第三近半径截到这个距离的固定小比例，保留所有磁窗为外部函数。给出共同外部时每组投影有该稿同一上盖，最后乘外部磁窗的固定绝对矩。所得正的森林权只依赖**相对**热位置。对固定 $n$ 传到连续位置，权可直接把格距换为欧氏距离的固定倍，下端不再截断。其在任一有界盒的积分除以 $n!$ 仍至多 $C^n n^{-\gamma n}$，$\gamma>0$，见同页的体积计数。现在令第一枚热位置的时间作共同平移坐标，其可用长度至多 $t$。其余时间差限制在 $[-t,t]$ 内，先放宽到 $[-1,1]$，固定第一时间为零的剩余积分仍有上述整级数界，因为可同时把第一时间在 $[0,1]$ 积分并适当扩大公共盒。当 $n\ge2$，恢复 $[-t,t]$ 后余积分趋零。支配收敛给 (5)。

严格正时间磁向量有任意正的有限时间间隙可向内平移，因而在 $H$ 的所有幂的定义域内，且在其型域为核。具体地，用 $e^{-uH}$ 将 Hilbert 稠密集逼近任意型向量的 $e^{-uH}$ 正则化，再送 $u\downarrow0$。由[演化 (1)](evolution.md)和 (5)，$H-H_b+[b]^2/2$ 在此核上等于 (2)。由闭图定理，同域的各个平移能量型范数等价，故等式及实线性延到共同型域。最后把 $b$ 换为 $\pm Lb$，利用 $H_{\pm L b}$ 的有限下界，得到 $|\mathfrak e(b)[\psi]|\le H[\psi]/L+C_{L,b}\|\psi\|^2$，即 (1)。

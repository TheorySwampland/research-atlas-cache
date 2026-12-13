# 从散射分子反演双粒子相对热迹

用[迹分解 (2)](trace-resolvent.md)和[取壳 (1)–(2)](trace-shell.md)。$E_*=\sqrt{4m^2+|K|^2}$，$u=E_*-E$，$z=e^{-TE}$。记
$$
        a_0=2\pi R_0(0),\qquad
        A_L=\log(mL)+a_0,\qquad
        \mathfrak B(A)=\int_0^\infty
              \frac{e^{-y}\,dy}{y[(A-\log y)^2+\pi^2]} .
$$
$R_0$ 是[严格升温下的零次角振幅 (1)](repulsive.md)中的实际函数。则
$$
       \boxed{\quad
           \int \operatorname{Tr}\mathcal R_L(K)\,d\bar K
              =-\frac{m}{\pi L}e^{-2mL}\mathfrak B(A_L)
                  +O\!\left(\frac{e^{-2mL}(1+\log L)^2}{L^2}\right).
                         \quad}
 \tag{1}
$$
此页是无限平面的相对迹。接回原格时另有[真实偶迹 (1)](trace-pair.md)的多项对数误差。

## 两个径向分母合并为一个极点

取 $0<\theta<\pi/2$，$|u|\le c_0,\ |\arg u|\le\pi-\theta$，$u\ne0$。以下在足够小的固定 $K$ 邻域对几乎处处 $K$ 一致。由[离壳上盖 (4)](trace-resolvent.md)及[能量角平均 (1)](trace-shell.md)，
$$
       \mathcal T_K(z)
        =\frac{Y_K(-u,z)}{T^2 z^2 u}
          +O_\theta\left(
            \big(1+|K|^2/|u|\big)\log^2\frac2{|u|}\right).
 \tag{2}
$$
确实 $D$ 项在 $v=h_K(q)-E_*$ 的小段至多给一次对数。在 $\tau$ 项取固定小段 $0\le v\le v_0$，其余位置分母有固定正下盖。小段积分的分母倒数为
$$
         \frac{1}{(z-d(q))^2}
           =\frac{1}{T^2 z^2}
                  \left(\frac{1}{(v+u)^2}
                          +O_\theta((v+|u|)^{-1})\right),
$$
因为 $d(q)=z e^{-T(v+u)}$。写 $Y_K(v,z)=Y_K(-u,z)+O(|v+u|\sup|\partial_v Y_K|)$，导数由共同稍大圆估计。利用 $\int_0^{v_0}(v+u)^{-2}dv=1/u-1/(v_0+u)$ 得 (2)。

令 $u'=2m-\sqrt{E^2-|K|^2}$。$u'=u(E_*/(2m)+O(u))$，对数支与阈下相同。因此[散射分子 (2)](trace-shell.md)、[零次角振幅 (1)](repulsive.md)给
$$
     \boxed{\quad
       Tz\,\mathcal T_K(z)
         =-\frac{1}{u[\log(m/u)+a_0]}
          +O_\theta\left(
            (1+|K|^2/|u|)\log^2\frac2{|u|}\right).
                   \quad}
 \tag{3}
$$
事实上把 $u'$ 的对数改成 $u$ 的对数，差至多 $C(|K|^2+|u|)$，$R_0(u')$ 可换成 $R_0(0)$。非零次角谐波的总和在前向仅 $O(|u|^2)$。因此此处所需的不是对每个固定角动量分别取极限的断言。

## 围绕转移谱的积分

按[相对迹定义](relative.md)，对 $P,d$ 用 $z^{L/T}$ 的主支泛函演算，
$$
        \operatorname{Tr}\mathcal R_L(K)
            =\frac1{2\pi i}\int_{\Gamma} z^{L/T}
                                         \mathcal T_K(z)\,dz .
 \tag{4}
$$
围道沿正实谱段 $[0,d_*]$ 外逆时针，$d_*=e^{-TE_*}$。在上端 $z=d_* e^{Tu}$ 的坐标内，从 $u=c_1 e^{-i(\pi-\theta)}$ 沿射线至半径 $1/L$，逆时针经右半侧小圆到上方射线，再出至 $c_1e^{i(\pi-\theta)}$。$c_1>0$ 固定充分小。其余弧从上方回到原点、由原点下方返回起点，可取两条固定辐角的直线段，模至多 $d_*e^{-T c_1\cos\theta}$，不穿过负实轴。

在原点处可直接取两条开线段。先对 $[0,d_*]$ 的每个标量谱值用该围道，对正谱值将角点内缩封口后取极限，零值两边为零。由于在两条开线段上预解式范数至多 $C/|z|$，可由谱定理作算子积分。取差后用[核式 (1)](trace-resolvent.md)，$d$ 可选全域有正下界，故接近零时 $S(z)$ 光滑有界，$\tau$ 核各固定阶导数至多 $C/|z|$，足以交换迹与积分。其余弧在割线外，固定 $L$ 时同样成立。这给 (4)，包括 $L/T$ 非整数。

离开 $K=0$ 的固定邻域，所有可能有贡献的 $K$ 仍在[小动量截断](relative.md)内，$E_*\ge2m+\delta$，$\delta>0$。这时可用相同开线段并选到谱顶右侧固定小距离的弧，整个模小于 $e^{-T(2m+\delta/2)}$。由离谱的固定距离及核界，贡献有严格指数余量。

## 一条对数割线

在 (4) 的上端令 $w=L u$，有 $dz=Tz\,du$。由 (3)，主项为 $-e^{-LE_*}$ 乘
$$
          \frac1{2\pi i}\int_{\mathcal H}
                 \frac{e^w}{w(A_L-\log w)}\,dw .
$$
$\mathcal H$ 从下侧射线绕半径一的右侧，再沿上方出至无穷。延长射线只损失指数小量，射线上 $A_L-\log w$ 的虚部远离零。对大 $L$，正实极点 $e^{A_L}$ 在所绕的左侧区域之外。将两射线移到负轴两边，内圆缩至零，内圆代价为 $O(1/|\log r|)$，外弧由实部为负的指数控制。负轴两边取 $\log w=\log y\pm i\pi$ 得到的恰为 $\mathfrak B(A_L)$，符号为正。连同 (3) 本身的负号，有
$$
       \operatorname{Tr}\mathcal R_L(K)
          = e^{-LE_*}\left[-\mathfrak B(A_L)
           +O\!\left((1+L|K|^2)
                           (1+\log L)^2/L\right)\right].
 \tag{5}
$$
余项只需对 $|w|\ge1$ 的两条射线和单位弧绝对积分。$e^{\operatorname{Re}w}$ 沿射线指数下降。

最后
$$
        \int_{\mathbb R^2} e^{-LE_*}\frac{d^2K}{(2\pi)^2}
              =\frac{e^{-2mL}}{2\pi}
                          \left(\frac{2m}{L}+\frac1{L^2}\right).
$$
在零附近保留固定小球只改指数余项，乘 $L|K|^2$ 也不改量级。$\mathfrak B$ 由定义在全实轴有界，得 (1)。

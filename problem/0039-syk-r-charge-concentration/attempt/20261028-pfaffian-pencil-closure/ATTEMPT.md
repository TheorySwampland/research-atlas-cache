# Actual Pfaffian pencil closure

- **目标：** 继续实际 Pfaffian 复形路线，优先闭合二阶 compound 的系数秩二剩余；第一壁仍为所有奇数 $q\ge11$、$N=3q+3$ 的 $H_C^{q+1}=0$。
- **路线：** 同一实际 ternary net 的辅助铅笔、完整 body 模块的二生成元 Koszul 复形、系数空间增长与实际矩阵压缩 incidence。
- **状态：** 本批完成，2026-10-28；完整二阶单射、第一壁和完整 RC 尚未解决。
- **一句话结论：** 对所有奇数 $q\ge9$ 闭合实际 rank-two source 的全部 Grassmann auxiliary pencils，并对奇数 $q\ge11$ 排除一类含秩四成员的非可分解铅笔；关键新桥梁是最小 body shadow 的精确分类和同一 net 在每条系数直线上的 compound 次数缺口。

## Starting point

上一批为 [actual-pfaffian-eta-compound](../20261028-actual-pfaffian-eta-compound/ATTEMPT.md)，固定提交
`690b1809bb04fb7042d50767d823a35ce5663105`。参考仓库仍固定于
`41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`，单元
`research/syk-r-charge-concentration-3/work/`。本批初次读取工作仓库
`main` 为 `c2b1edcb83cf0e047aa05ab21368e0fe36fa28cb`；只写当前尝试目录。

已有 $k=1$ 的准确范围为奇数 $q\ge7$、body degree $b\le q$；二阶
三形式 primitive 排除及实际 rank-one raw-source 排除从奇数 $q\ge9$
成立。二阶 raw source 的完整系数秩至少二部分仍为首要缺口。不能将
辅助铅笔排除、有限验秩或某一个 compound 的单射等同于完整 RC。

## Notes

- [完整 Grassmann-pencil 排除](work/common-pfaffian-pencil.md)：奇数 $q\ge9$，覆盖 conic、nonisotropic、全部 body 通道及其混合。
- [body 的最小线性 shadow 分类](work/body-rank-three.md)：等号三维迫使共同 singular annihilator；保留正 ideal 中的 sharpness 例子。
- [实际 binary compound 次数缺口](work/binary-compound-gap.md)：同一 actual net 的每条系数直线同时成立，并推出实际 raw rank-two source 的线性 shadow 至少四维。
- [实际二生成元 Koszul 复形](work/two-form-koszul.md)：完整 quotient 和 homology；中间 cochain obstruction 没有被删去。
- [非可分解辅助铅笔](work/nondecomposable-pencil.md)：统一切平面展开，及一类 $8\le c(K)\le9$ 的真实非可分解铅笔排除。

范围与证明链见 [成果记录](output/RESULT.md)，下一步见 [交接](work/HANDOFF.md)，
输入与核查见 [来源审计](source-audit.md)。没有进行有限物理参数验秩。
